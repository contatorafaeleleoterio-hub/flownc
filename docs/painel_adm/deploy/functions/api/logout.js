import { getSessionTokenFromCookie } from './_auth.js';

export async function onRequestPost({ request, env }) {
  try {
    const token = getSessionTokenFromCookie(request);
    if (token) {
      await env.FLOWNC_PAINEL.delete(`session:${token}`);
    }
    
    const cookie = `session_token=; Path=/; HttpOnly; Secure; SameSite=Strict; Max-Age=0`;
    return new Response(JSON.stringify({ ok: true }), {
      status: 200,
      headers: {
        'Content-Type': 'application/json',
        'Set-Cookie': cookie
      }
    });
  } catch (e) {
    return new Response(JSON.stringify({ error: e.message }), {
      status: 500,
      headers: { 'Content-Type': 'application/json' }
    });
  }
}
