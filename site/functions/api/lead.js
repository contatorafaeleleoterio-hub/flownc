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

  // Passo 4 (opcional): aviso por e-mail. Dispara e esquece.
  if (env.RESEND_API_KEY) {
    try {
      await fetch('https://api.resend.com/emails', {
        method: 'POST',
        headers: {
          Authorization: `Bearer ${env.RESEND_API_KEY}`,
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({
          from: 'FlowNC <onboarding@resend.dev>',
          to: [env.LEAD_NOTIFY_TO || 'contato.flownc@gmail.com'],
          subject: `Novo lead FlowNC: ${email}`,
          text: `E-mail: ${email}\nNome: ${nome || '-'}\nOrigem: ${origem}\nVersao: ${versao}`,
        }),
      });
    } catch (e) {
      console.error('lead: falha ao enviar aviso Resend', e);
    }
  }

  return json(200, { ok: true });
}
// Métodos diferentes de POST recebem 405 automático do Pages (sem handler).
