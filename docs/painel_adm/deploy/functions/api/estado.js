import { verificarAutenticacao } from './_auth.js';

export async function onRequestGet({ request, env }) {
  try {
    const authResult = await verificarAutenticacao(request, env);
    if (!authResult.valido) {
      return new Response(JSON.stringify({ error: "Não autorizado" }), {
        status: 401,
        headers: { 'Content-Type': 'application/json' }
      });
    }

    let estadoRaw = await env.FLOWNC_PAINEL.get("flownc:painel");
    if (!estadoRaw) {
      return new Response(JSON.stringify({ error: "Estado não encontrado no KV. Favor inicializar o banco." }), {
        status: 404,
        headers: { 'Content-Type': 'application/json' }
      });
    }

    const estado = JSON.parse(estadoRaw);
    estado.analytics = calcularAnalytics(estado);

    return new Response(JSON.stringify(estado), {
      status: 200,
      headers: { 'Content-Type': 'application/json' }
    });
  } catch (e) {
    return new Response(JSON.stringify({ error: e.message }), {
      status: 500,
      headers: { 'Content-Type': 'application/json' }
    });
  }
}

export async function onRequestPost({ request, env }) {
  try {
    const authResult = await verificarAutenticacao(request, env);
    if (!authResult.valido) {
      return new Response(JSON.stringify({ error: "Não autorizado" }), {
        status: 401,
        headers: { 'Content-Type': 'application/json' }
      });
    }

    const isAgente = authResult.tipo === 'agente';
    const payload = await request.json();
    let estadoRaw = await env.FLOWNC_PAINEL.get("flownc:painel");
    let estadoAtual = estadoRaw ? JSON.parse(estadoRaw) : {};

    if (isAgente) {
      estadoAtual.gates = payload.gates || estadoAtual.gates;
      estadoAtual.itens = payload.itens || estadoAtual.itens;
      estadoAtual.dividas_sincronia = payload.dividas_sincronia || estadoAtual.dividas_sincronia;
      estadoAtual.historico_sessoes = payload.historico_sessoes || estadoAtual.historico_sessoes;
      estadoAtual.atualizado_por = "agente";
    } else {
      estadoAtual.gates = payload.gates || estadoAtual.gates;
      estadoAtual.itens = payload.itens || estadoAtual.itens;
      estadoAtual.roadmap = payload.roadmap || estadoAtual.roadmap;
      estadoAtual.pendencias = payload.pendencias || estadoAtual.pendencias;
      estadoAtual.dividas_sincronia = payload.dividas_sincronia || estadoAtual.dividas_sincronia;
      estadoAtual.historico_sessoes = payload.historico_sessoes || estadoAtual.historico_sessoes;
      estadoAtual.atualizado_por = "humano";
    }

    estadoAtual.atualizado_em = new Date().toISOString();
    delete estadoAtual.analytics;

    await env.FLOWNC_PAINEL.put("flownc:painel", JSON.stringify(estadoAtual));

    return new Response(JSON.stringify({ ok: true, atualizado_em: estadoAtual.atualizado_em }), {
      status: 200,
      headers: { 'Content-Type': 'application/json' }
    });
  } catch (e) {
    return new Response(JSON.stringify({ error: e.message }), {
      status: 500,
      headers: { 'Content-Type': 'application/json' }
    });
  }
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
