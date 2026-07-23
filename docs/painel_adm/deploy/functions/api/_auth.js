export function getSessionTokenFromCookie(request) {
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

export async function verificarAutenticacao(request, env) {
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
