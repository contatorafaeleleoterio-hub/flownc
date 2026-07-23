import urllib.request
import urllib.error
import json
import http.cookiejar

BASE_URL = "https://flownc-painel.pages.dev"
SENHA = "MVLDNNJQPWdkIYOAcjIg1DAkuE2J2npa"
TOKEN_AGENTE = "cS2claRiUyO+/cdwCvWPNQrJ7hmwMza2"
HEADERS = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"}

def make_req(url, data=None, headers=None, method=None):
    h = dict(HEADERS)
    if headers:
        h.update(headers)
    body = json.dumps(data).encode('utf-8') if isinstance(data, dict) else data
    return urllib.request.Request(url, data=body, headers=h, method=method)

def test_e2e():
    print("=== TESTES END-TO-END FLOWNC-PAINEL ===")
    
    # 13. Abrir URL e ver se responde 200
    print("\n[Passo 13] Verificando index.html (tela de login)...")
    req = make_req(BASE_URL)
    with urllib.request.urlopen(req) as resp:
        html = resp.read().decode('utf-8')
        assert resp.status == 200
        assert "FlowNC" in html
        assert "login" in html.lower() or "senha" in html.lower()
        print("[OK] Página inicial de login respondendo 200 OK.")

    # Teste 401 sem auth em /api/estado
    print("\n[Passo 13b] Verificando GET /api/estado sem auth (deve dar 401)...")
    req = make_req(f"{BASE_URL}/api/estado")
    try:
        urllib.request.urlopen(req)
        assert False, "Deveria ter retornado 401"
    except urllib.error.HTTPError as e:
        assert e.code == 401
        print("[OK] GET /api/estado sem auth retornou 401 Unauthorized.")

    # 14. POST /api/login com senha errada (401) e senha certa (200 + cookie)
    print("\n[Passo 14] Testando autenticação por senha...")
    req = make_req(f"{BASE_URL}/api/login", data={"senha": "errada"}, headers={"Content-Type": "application/json"})
    try:
        urllib.request.urlopen(req)
        assert False, "Senha errada deveria ter retornado 401"
    except urllib.error.HTTPError as e:
        assert e.code == 401
        print("[OK] Senha errada retornou 401.")

    cj = http.cookiejar.CookieJar()
    opener = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(cj))
    req = make_req(f"{BASE_URL}/api/login", data={"senha": SENHA}, headers={"Content-Type": "application/json"})
    with opener.open(req) as resp:
        assert resp.status == 200
        data = json.loads(resp.read().decode('utf-8'))
        assert data.get("ok") is True
        print("[OK] Senha correta retornou 200 e setou cookie de sessão.")

    # 15. Analytics batem com schema-estado.json
    print("\n[Passo 15] Verificando analytics no GET /api/estado com a sessão humana...")
    req = make_req(f"{BASE_URL}/api/estado")
    with opener.open(req) as resp:
        assert resp.status == 200
        estado = json.loads(resp.read().decode('utf-8'))
        analytics = estado.get("analytics", {})
        print(f"Analytics recebidos: {json.dumps(analytics, indent=2)}")
        assert analytics.get("gate_atual") == 6
        assert analytics.get("progresso_pct") == 71
        print("[OK] Analytics batem exatamente com o schema-estado.json semeado!")

    # 16. Testar POST /api/estado (persistência)
    print("\n[Passo 16] Testando atualização e persistência (POST /api/estado)...")
    estado["historico_sessoes"].append({
        "sessao": 19,
        "data": "2026-07-23",
        "resumo": "Deploy Cloudflare Pages realizado com sucesso",
        "origem": "gemini"
    })
    req = make_req(f"{BASE_URL}/api/estado", data=estado, headers={"Content-Type": "application/json"}, method="POST")
    with opener.open(req) as resp:
        assert resp.status == 200
        res = json.loads(resp.read().decode('utf-8'))
        assert res.get("ok") is True
        print("[OK] POST /api/estado gravou alterações no KV.")

    # Conferir se persistiu (GET de novo)
    req = make_req(f"{BASE_URL}/api/estado")
    with opener.open(req) as resp:
        estado2 = json.loads(resp.read().decode('utf-8'))
        assert len(estado2["historico_sessoes"]) == 2
        assert estado2["historico_sessoes"][-1]["sessao"] == 19
        print("[OK] F5 / Re-fetch confirmou persistência das alterações no KV.")

    # 17. Testar Logout
    print("\n[Passo 17] Testando logout...")
    req = make_req(f"{BASE_URL}/api/logout", data=b"{}", headers={"Content-Type": "application/json"}, method="POST")
    with opener.open(req) as resp:
        assert resp.status == 200
        print("[OK] Logout respondido com 200.")

    # Tentar GET /api/estado com a sessão destruída
    req = make_req(f"{BASE_URL}/api/estado")
    try:
        opener.open(req)
        assert False, "Sessão deslogada deveria falhar com 401"
    except urllib.error.HTTPError as e:
        assert e.code == 401
        print("[OK] GET após logout retornou 401 como esperado.")

    # 18 [CRÍTICO]. Testar Bearer Token do Agente
    print("\n[Passo 18 - CRÍTICO] Testando autenticação de agente via Bearer Token...")
    req = make_req(f"{BASE_URL}/api/estado", headers={"Authorization": f"Bearer {TOKEN_AGENTE}"})
    with urllib.request.urlopen(req) as resp:
        assert resp.status == 200
        estado_agente = json.loads(resp.read().decode('utf-8'))
        assert "analytics" in estado_agente
        print("[OK CRÍTICO] Bearer Token do agente autenticou perfeitamente e retornou 200 OK com analytics!")

    print("\n==========================================")
    print("TODOS OS TESTES END-TO-END PASSARAM COM SUCESSO!")
    print("==========================================")

if __name__ == "__main__":
    test_e2e()
