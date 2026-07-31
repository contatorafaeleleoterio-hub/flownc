// Pages Function: POST /api/lead
// Grava o e-mail capturado na página de vendas no D1 (binding env.DB) e,
// opcionalmente, avisa o Gmail do Mestre via Resend (se RESEND_API_KEY existir).
// Regra de ouro: nunca travar a conversão. Erro interno vira 200 — o front
// dispara "e esquece" e baixa de qualquer jeito.

const EMAIL_RE = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;

function json(status, body) {
  return new Response(JSON.stringify(body), {
    status,
    headers: { 'Content-Type': 'application/json' },
  });
}

export async function onRequestPost({ request, env }) {
  let data;
  try {
    data = await request.json();
  } catch {
    return json(400, { ok: false, erro: 'json_invalido' });
  }

  // Honeypot: humano não preenche site_url. Se veio preenchido, finge sucesso e descarta.
  if (data && typeof data.site_url === 'string' && data.site_url.trim() !== '') {
    return json(200, { ok: true });
  }

  const email = String(data?.email ?? '').trim().toLowerCase();
  const nome = data?.nome ? String(data.nome).trim().slice(0, 120) : null;
  const origem = data?.origem === 'mobile' ? 'mobile' : 'desktop';
  const versao = data?.versao ? String(data.versao).trim().slice(0, 8) : 'C';

  if (!email || email.length > 254 || !EMAIL_RE.test(email)) {
    return json(400, { ok: false, erro: 'email_invalido' });
  }

  try {
    await env.DB.prepare(
      `INSERT INTO leads (email, nome, versao, origem)
       VALUES (?1, ?2, ?3, ?4)
       ON CONFLICT(email) DO NOTHING`
    )
      .bind(email, nome, versao, origem)
      .run();
  } catch (e) {
    // Banco fora do ar não pode travar o download: registra e segue.
    console.error('lead: falha ao gravar no D1', e);
    return json(200, { ok: true, avisado: false });
  }

  // E-mails via Resend (dispara e esquece — nunca travam a resposta).
  // FROM: enquanto não houver domínio verificado no Resend, usar o padrão
  // onboarding@resend.dev (só entrega para o dono da conta — o aviso interno
  // funciona; o de boas-vindas ao lead NÃO sai). Com domínio verificado,
  // definir LEAD_FROM (ex.: "FlowNC <contato@flownc.com.br>") e os dois saem.
  const DOWNLOAD_URL = env.DOWNLOAD_URL || 'https://flownc-site.pages.dev/baixar.zip';

  if (env.RESEND_API_KEY) {
    const FROM = env.LEAD_FROM || 'FlowNC <onboarding@resend.dev>';
    const REPLY_TO = env.LEAD_NOTIFY_TO || 'contato.flownc@gmail.com';

    const enviar = async (payload) => {
      const res = await fetch('https://api.resend.com/emails', {
        method: 'POST',
        headers: {
          Authorization: `Bearer ${env.RESEND_API_KEY}`,
          'Content-Type': 'application/json',
        },
        body: JSON.stringify(payload),
      });
      if (!res.ok) console.error('lead: Resend recusou', res.status, await res.text());
      return res;
    };

    // 1) Boas-vindas ao lead (relacionamento + link + instrução SmartScreen).
    //    Reply-To = Gmail do Mestre: o testador responde e abre o canal direto.
    try {
      const tratamento = nome ? `Olá, ${nome}!` : 'Olá!';
      await enviar({
        from: FROM,
        to: [email],
        reply_to: REPLY_TO,
        subject: 'Seu download do FlowNC Beta — obrigado pela confiança',
        text:
`${tratamento}

Obrigado por se cadastrar para testar o FlowNC — o editor CNC em português que monta a fila inteira de programas em minutos.

Seu link de download (Windows, .zip, ~214 MB):
${DOWNLOAD_URL}

Como abrir (leva 1 minuto):
1. Extraia o ZIP em qualquer pasta do PC.
2. Dê dois cliques em FlowNC.exe.
3. Se o Windows mostrar o aviso azul "O Windows protegeu o computador" (SmartScreen), clique em "Mais informações" e depois em "Executar assim mesmo". O aviso aparece porque o beta ainda não tem assinatura digital paga — o programa roda 100% offline e não mexe em nada além das pastas que você escolher.

O beta é gratuito durante a fase de testes. Em troca, pedimos só uma coisa: seu feedback. Achou um problema, sentiu falta de algo ou quer sugerir uma melhoria? É só RESPONDER este e-mail — cai direto comigo.

Abraço,
Equipe FlowNC
FlowNC — contato.flownc@gmail.com`,
      });
    } catch (e) {
      console.error('lead: falha ao enviar boas-vindas Resend', e);
    }

    // 2) Aviso interno ao Mestre.
    try {
      await enviar({
        from: FROM,
        to: [REPLY_TO],
        subject: `Novo lead FlowNC: ${email}`,
        text: `E-mail: ${email}\nNome: ${nome || '-'}\nOrigem: ${origem}\nVersao: ${versao}`,
      });
    } catch (e) {
      console.error('lead: falha ao enviar aviso Resend', e);
    }
  }

  return json(200, { ok: true });
}
// Métodos diferentes de POST recebem 405 automático do Pages (sem handler).
