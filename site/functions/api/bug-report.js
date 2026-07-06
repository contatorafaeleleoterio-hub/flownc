// Pages Function: POST /api/bug-report
// Recebe o reporte de bug do app desktop (fila offline-first, contrato
// 02-CONTEXTO-FLOWNC.md §16 bloco I) e grava no D1 (binding env.DB).
// Regra de ouro: nunca travar o app — erro interno vira 200, o app so
// tenta de novo no proximo gatilho de retry (fila fica pending do lado dele).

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

  const descricao = String(data?.descricao ?? '').trim().slice(0, 4000);
  if (!descricao) {
    return json(400, { ok: false, erro: 'descricao_vazia' });
  }

  const versao = data?.versao ? String(data.versao).trim().slice(0, 32) : null;
  const maquinaAtiva = data?.maquina_ativa ? String(data.maquina_ativa).trim().slice(0, 120) : null;
  const tela = data?.tela ? String(data.tela).trim().slice(0, 60) : null;
  const origem = data?.origem === 'mobile' ? 'mobile' : 'desktop';
  const criadoEm = data?.criado_em ? String(data.criado_em).trim().slice(0, 40) : new Date().toISOString();

  try {
    await env.DB.prepare(
      `INSERT INTO bug_reports (descricao, versao, maquina_ativa, tela, origem, criado_em)
       VALUES (?1, ?2, ?3, ?4, ?5, ?6)`
    )
      .bind(descricao, versao, maquinaAtiva, tela, origem, criadoEm)
      .run();
  } catch (e) {
    console.error('bug-report: falha ao gravar no D1', e);
    return json(200, { ok: true, gravado: false });
  }

  return json(200, { ok: true });
}
// Metodos diferentes de POST recebem 405 automatico do Pages (sem handler).
