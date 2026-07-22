/**
 * FlowNC — Cloudflare Worker para Painel de Gestão
 * Namespace KV Necessário: FLOWNC_PAINEL (com binds para env.FLOWNC_PAINEL)
 * Secrets Necessários:
 *   - PAINEL_SENHA (senha de acesso do Mestre)
 *   - PAINEL_TOKEN_AGENTE (token Bearer utilizado pelo Claude Code / Agente)
 */

export default {
  async fetch(request, env, ctx) {
    const url = new URL(request.url);
    const method = request.method;

    // Cabeçalhos CORS padrão para permitir desenvolvimento local
    const corsHeaders = {
      'Access-Control-Allow-Origin': '*',
      'Access-Control-Allow-Methods': 'GET, POST, OPTIONS',
      'Access-Control-Allow-Headers': 'Content-Type, Authorization',
      'Access-Control-Allow-Credentials': 'true'
    };

    if (method === 'OPTIONS') {
      return new Response(null, { headers: corsHeaders });
    }

    try {
      // 1. Rota de Login
      if (url.pathname === '/api/login' && method === 'POST') {
        const { senha } = await request.json();
        
        if (!env.PAINEL_SENHA) {
          return new Response(JSON.stringify({ error: "Configuração incompleta: PAINEL_SENHA não definida no Worker" }), {
            status: 500,
            headers: { ...corsHeaders, 'Content-Type': 'application/json' }
          });
        }

        if (senha === env.PAINEL_SENHA) {
          const sessionToken = crypto.randomUUID();
          
          // Salva sessão no KV com TTL de 7 dias (604800 segundos)
          await env.FLOWNC_PAINEL.put(`session:${sessionToken}`, "valid", { expirationTtl: 604800 });

          // Retorna cookie de sessão HttpOnly
          const cookie = `session_token=${sessionToken}; Path=/; HttpOnly; Secure; SameSite=Strict; Max-Age=604800`;
          return new Response(JSON.stringify({ ok: true }), {
            status: 200,
            headers: {
              ...corsHeaders,
              'Content-Type': 'application/json',
              'Set-Cookie': cookie
            }
          });
        } else {
          return new Response(JSON.stringify({ error: "Senha inválida" }), {
            status: 401,
            headers: { ...corsHeaders, 'Content-Type': 'application/json' }
          });
        }
      }

      // 2. Rota de Logout
      if (url.pathname === '/api/logout' && method === 'POST') {
        const token = getSessionTokenFromCookie(request);
        if (token) {
          await env.FLOWNC_PAINEL.delete(`session:${token}`);
        }
        
        const cookie = `session_token=; Path=/; HttpOnly; Secure; SameSite=Strict; Max-Age=0`;
        return new Response(JSON.stringify({ ok: true }), {
          status: 200,
          headers: {
            ...corsHeaders,
            'Content-Type': 'application/json',
            'Set-Cookie': cookie
          }
        });
      }

      // Validação de Autenticação para todas as demais rotas /api/*
      if (url.pathname.startsWith('/api/')) {
        let authResult = await verificarAutenticacao(request, env);
        if (!authResult.valido) {
          return new Response(JSON.stringify({ error: "Não autorizado" }), {
            status: 401,
            headers: { ...corsHeaders, 'Content-Type': 'application/json' }
          });
        }

        const isAgente = authResult.tipo === 'agente';

        // 3. Rota GET /api/estado
        if (url.pathname === '/api/estado' && method === 'GET') {
          let estadoRaw = await env.FLOWNC_PAINEL.get("flownc:painel");
          
          if (!estadoRaw) {
            return new Response(JSON.stringify({ error: "Estado não encontrado no KV. Favor inicializar o banco." }), {
              status: 404,
              headers: { ...corsHeaders, 'Content-Type': 'application/json' }
            });
          }

          const estado = JSON.parse(estadoRaw);
          
          // Calcula o bloco de analytics on-the-fly
          estado.analytics = calcularAnalytics(estado);

          return new Response(JSON.stringify(estado), {
            status: 200,
            headers: { ...corsHeaders, 'Content-Type': 'application/json' }
          });
        }

        // 4. Rota POST /api/estado
        if (url.pathname === '/api/estado' && method === 'POST') {
          const payload = await request.json();
          let estadoRaw = await env.FLOWNC_PAINEL.get("flownc:painel");
          let estadoAtual = estadoRaw ? JSON.parse(estadoRaw) : {};

          // Merge raso por seção autorizada conforme PLANO-PAINEL-GESTAO-ONLINE.md
          // O agente só pode escrever em: gates, itens, dividas_sincronia, historico_sessoes
          // O Mestre (humano) pode editar tudo.
          if (isAgente) {
            estadoAtual.gates = payload.gates || estadoAtual.gates;
            estadoAtual.itens = payload.itens || estadoAtual.itens;
            estadoAtual.dividas_sincronia = payload.dividas_sincronia || estadoAtual.dividas_sincronia;
            estadoAtual.historico_sessoes = payload.historico_sessoes || estadoAtual.historico_sessoes;
            estadoAtual.atualizado_por = "agente";
          } else {
            // Humano edita tudo
            estadoAtual.gates = payload.gates || estadoAtual.gates;
            estadoAtual.itens = payload.itens || estadoAtual.itens;
            estadoAtual.roadmap = payload.roadmap || estadoAtual.roadmap;
            estadoAtual.pendencias = payload.pendencias || estadoAtual.pendencias;
            estadoAtual.dividas_sincronia = payload.dividas_sincronia || estadoAtual.dividas_sincronia;
            estadoAtual.historico_sessoes = payload.historico_sessoes || estadoAtual.historico_sessoes;
            estadoAtual.atualizado_por = "humano";
          }

          estadoAtual.atualizado_em = new Date().toISOString();

          // Remove o bloco analytics antes de persistir para manter banco limpo
          delete estadoAtual.analytics;

          await env.FLOWNC_PAINEL.put("flownc:painel", JSON.stringify(estadoAtual));

          return new Response(JSON.stringify({ ok: true, atualizado_em: estadoAtual.atualizado_em }), {
            status: 200,
            headers: { ...corsHeaders, 'Content-Type': 'application/json' }
          });
        }
      }

      // Rota padrão 404
      return new Response("Not Found", { status: 404 });

    } catch (e) {
      return new Response(JSON.stringify({ error: e.message }), {
        status: 500,
        headers: { ...corsHeaders, 'Content-Type': 'application/json' }
      });
    }
  }
};

/* ============================================================
   FUNÇÕES AUXILIARES
   ============================================================ */

function getSessionTokenFromCookie(request) {
  const cookieHeader = request.headers.get('Cookie');
  if (!cookieHeader) return null;

  const cookies = cookieHeader.split(';');
  for (let cookie of cookies) {
    const [name, value] = cookie.trim().split('=');
    if (name === 'session_token') {
      return value;
    }
  }
  return null;
}

async function verificarAutenticacao(request, env) {
  // 1. Verifica token do agente (Authorization Bearer)
  const authHeader = request.headers.get('Authorization');
  if (authHeader && authHeader.startsWith('Bearer ')) {
    const token = authHeader.substring(7);
    if (env.PAINEL_TOKEN_AGENTE && token === env.PAINEL_TOKEN_AGENTE) {
      return { valido: true, tipo: 'agente' };
    }
  }

  // 2. Verifica token de sessão (cookie) para humanos
  const sessionToken = getSessionTokenFromCookie(request);
  if (sessionToken) {
    const sessionVal = await env.FLOWNC_PAINEL.get(`session:${sessionToken}`);
    if (sessionVal === "valid") {
      return { valido: true, tipo: 'humano' };
    }
  }

  return { valido: false };
}

function calcularAnalytics(estado) {
  const gates = estado.gates || [];
  const itens = estado.itens || [];
  const dividas = estado.dividas_sincronia || [];
  const pendencias = estado.pendencias || [];

  // 1. progresso_pct
  const gatesDone = gates.filter(g => g.status === 'done').length;
  const progresso_pct = gates.length > 0 ? Math.round((gatesDone / gates.length) * 100) : 0;

  // 2. gate_atual
  const activeGate = gates.find(g => g.status === 'active');
  const gate_atual = activeGate ? activeGate.id : (gatesDone + 1 <= gates.length ? gatesDone + 1 : null);

  // 3. dividas_sincronia_count
  const dividas_sincronia_count = dividas.length;

  // 4. itens_por_status
  const itens_por_status = {
    concluido: 0,
    em_andamento: 0,
    pendente: 0,
    bloqueado: 0
  };

  itens.forEach(it => {
    if (itens_por_status[it.status] !== undefined) {
      itens_por_status[it.status]++;
    } else {
      itens_por_status[it.status] = 1;
    }
  });

  // 5. pendencias_count
  const pendencias_count = pendencias.length;

  return {
    progresso_pct,
    gate_atual,
    dividas_sincronia_count,
    itens_por_status,
    pendencias_count
  };
}
