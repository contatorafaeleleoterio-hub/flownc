export async function onRequestPost({ request, env }) {
  try {
    const { senha } = await request.json();
    
    if (!env.PAINEL_SENHA) {
      return new Response(JSON.stringify({ error: "Configuração incompleta: PAINEL_SENHA não definida no Worker" }), {
        status: 500,
        headers: { 'Content-Type': 'application/json' }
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
          'Content-Type': 'application/json',
          'Set-Cookie': cookie
        }
      });
    } else {
      return new Response(JSON.stringify({ error: "Senha inválida" }), {
        status: 401,
        headers: { 'Content-Type': 'application/json' }
      });
    }
  } catch (e) {
    return new Response(JSON.stringify({ error: e.message }), {
      status: 500,
      headers: { 'Content-Type': 'application/json' }
    });
  }
}
