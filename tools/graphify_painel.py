"""Painel de Diagnostico do FlowNC a partir do grafo do graphify.

Le graphify-out/graph.json e gera um HTML legivel (PAINEL-DIAGNOSTICO.html)
com indicadores acionaveis: saude, limpeza/fora-do-lugar, pontos de atencao
(hotspots) e arquivos soltos. Escopo do grafo = so o app (ver .graphifyignore).

Uso:
    python tools/graphify_painel.py
Rode `graphify . --code-only` + `graphify cluster-only .` antes, para o grafo
refletir o codigo atual.
"""
from __future__ import annotations

import collections
import datetime
import html
import json
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
GRAPH = RAIZ / "graphify-out" / "graph.json"
CANONICO = RAIZ / "docs" / "_canonico" / "graphify"
SAIDA = CANONICO / "PAINEL-PADRAO.html"                 # painel canonico, sempre atual
FOTOS = CANONICO / "fotos-do-mapa"                       # acervo datado p/ conferencia

ENTRYPOINTS = {"cli.py", "web_shell.py", "app.py", "main.py", "__main__.py",
               "conftest.py", "__init__.py", "pyproject.toml", "build_exe.ps1"}


def area_de(f: str) -> str:
    if f == "(sem arquivo)":
        return "Externos (PySide6 / stdlib)"
    if f.startswith("flownc/tests"):
        return "Testes"
    if f.startswith("flownc/core"):
        return "Nucleo (core)"
    if f.startswith("flownc/ui/components"):
        return "UI - Componentes"
    if f.startswith("flownc/ui/screens"):
        return "UI - Telas"
    if f.startswith("flownc/ui/modals"):
        return "UI - Modais"
    if f.startswith("flownc/ui"):
        return "UI - Base"
    if f.startswith("flownc/"):
        return "App - Raiz"
    return "Outro"


def carregar():
    d = json.loads(GRAPH.read_text(encoding="utf-8"))
    nodes, links = d["nodes"], d["links"]
    id2file, file_nodes = {}, collections.Counter()
    for n in nodes:
        f = n.get("source_file") or "(sem arquivo)"
        id2file[n["id"]] = f
        file_nodes[f] += 1
    fan_out = collections.defaultdict(set)   # f -> arquivos que f usa
    fan_in = collections.defaultdict(set)    # f -> arquivos que usam f
    for e in links:
        s = id2file.get(e["source"]); t = id2file.get(e["target"])
        if s is None or t is None or s == t:
            continue
        fan_out[s].add(t); fan_in[t].add(s)
    commit = d.get("built_at_commit", "?")
    ncomm = len({n.get("community") for n in nodes})
    return d, file_nodes, fan_in, fan_out, commit, ncomm


def ciclos_de_arquivo(file_nodes, fan_out):
    """SCCs de tamanho > 1 no grafo de arquivos (dependencias circulares)."""
    files = [f for f in file_nodes if f != "(sem arquivo)"]
    idx = {f: i for i, f in enumerate(files)}
    sys.setrecursionlimit(10000)
    index = {}; low = {}; onstack = {}; stack = []; counter = [0]; sccs = []

    def strong(v):
        index[v] = low[v] = counter[0]; counter[0] += 1
        stack.append(v); onstack[v] = True
        for w in fan_out.get(v, ()):
            if w not in idx:
                continue
            if w not in index:
                strong(w); low[v] = min(low[v], low[w])
            elif onstack.get(w):
                low[v] = min(low[v], index[w])
        if low[v] == index[v]:
            comp = []
            while True:
                w = stack.pop(); onstack[w] = False; comp.append(w)
                if w == v:
                    break
            if len(comp) > 1:
                sccs.append(comp)
    for f in files:
        if f not in index:
            strong(f)
    return sccs


def calcular():
    _, file_nodes, fan_in, fan_out, commit, ncomm = carregar()
    files = [f for f in file_nodes if f != "(sem arquivo)"]

    def registro(f):
        return {
            "arquivo": f, "area": area_de(f), "nos": file_nodes[f],
            "usado_por": len(fan_in.get(f, ())), "usa": len(fan_out.get(f, ())),
            "quem_usa": sorted(fan_in.get(f, ())),
        }

    regs = {f: registro(f) for f in files}

    # Hotspots: arquivos de app (nao-teste) mais acoplados
    app = [regs[f] for f in files if f.startswith("flownc/") and "/tests/" not in f]
    hotspots = sorted(app, key=lambda r: -(r["usado_por"] + r["usa"]))[:8]

    # Ilhas reais: sem nenhuma conexao com outro arquivo (exceto marcadores)
    def eh_normal(f):
        base = Path(f).name
        return base in {"__init__.py", "pyproject.toml"} or f.endswith(".toml")
    ilhas = [regs[f] for f in files
             if regs[f]["usado_por"] == 0 and regs[f]["usa"] == 0 and not eh_normal(f)]
    ilhas.sort(key=lambda r: -r["nos"])

    # Fora do lugar: .py em tests/ que (a) nao e teste pytest E (b) e uma ILHA
    # no grafo (nao usa nem e usado por ninguem). O filtro de ilha evita marcar
    # o harness oficial de QA (qa_agent_test.py, que outros importam) e seus
    # satelites de captura (que importam o harness) como se fossem lixo.
    fora = []
    for f in files:
        base = Path(f).name
        if "/tests/" in f and base.endswith(".py") and not base.startswith("test_") \
                and base not in {"conftest.py", "__init__.py"} \
                and regs[f]["usado_por"] == 0 and regs[f]["usa"] == 0:
            fora.append({**regs[f],
                         "motivo": "Script solto na pasta de testes (nao e teste, nao tem laco)",
                         "acao": "Mover para tools/"})

    # NOTA: NAO detectamos "codigo morto" por conexao. O grafo perde edges de
    # imports qualificados (ex.: `config_store.save_config()`), gerando falso
    # positivo. Deteccao de morto exige grep/leitura, nao o grafo. Categoria removida.
    mortos = []

    ciclos = ciclos_de_arquivo(file_nodes, fan_out)

    # Areas: nos por area
    areas = collections.Counter()
    for f in file_nodes:
        areas[area_de(f)] += file_nodes[f]

    total = sum(file_nodes.values())
    app_nos = sum(c for f, c in file_nodes.items()
                  if f.startswith("flownc/") and "/tests/" not in f)
    test_nos = sum(c for f, c in file_nodes.items() if "/tests/" in f)
    n_testes = sum(1 for f in files if "/tests/" in f and Path(f).name.startswith("test_"))
    n_app_arq = sum(1 for f in files if f.startswith("flownc/") and "/tests/" not in f)

    return {
        "commit": commit, "ncomm": ncomm, "total_nos": total, "total_arq": len(files),
        "app_nos": app_nos, "test_nos": test_nos, "n_testes": n_testes, "n_app_arq": n_app_arq,
        "hotspots": hotspots, "ilhas": ilhas, "fora": fora, "mortos": mortos,
        "ciclos": ciclos, "areas": areas.most_common(),
        "gerado": datetime.datetime.now().strftime("%Y-%m-%d %H:%M"),
    }


# ---------- render ----------
def esc(s):
    return html.escape(str(s))


def semaforo(ok):
    return ("ok", "OK") if ok else ("alerta", "ATENCAO")


def render(d):
    cyc_ok = len(d["ciclos"]) == 0
    ilha_ok = len(d["ilhas"]) == 0
    fora_ok = len(d["fora"]) == 0
    cor_cyc, _ = semaforo(cyc_ok)

    # saude cards
    saude = [
        ("Dependencias circulares", "0" if cyc_ok else str(len(d["ciclos"])),
         "Arquivos que dependem um do outro em circulo (dificil de manter).",
         "ok" if cyc_ok else "alerta"),
        ("Arquivos soltos", str(len(d["ilhas"])),
         "No grafo mas sem ligacao com o resto (fora os __init__ vazios).",
         "ok" if ilha_ok else "aviso"),
        ("Fora do lugar", str(len(d["fora"])),
         "Arquivos numa pasta que nao combina com o que sao.",
         "ok" if fora_ok else "aviso"),
        ("Cobertura de testes", f'{d["n_testes"]} testes',
         f'para {d["n_app_arq"]} arquivos de app.', "ok"),
    ]

    def linha_arq(r, extra=""):
        return (f'<tr><td class="mono">{esc(r["arquivo"])}</td>'
                f'<td>{esc(r["area"])}</td>'
                f'<td class="num">{r["nos"]}</td>'
                f'<td class="num">{r["usado_por"]}</td>'
                f'<td class="num">{r["usa"]}</td>{extra}</tr>')

    # hotspots
    hs_rows = ""
    for r in d["hotspots"]:
        quem = r["quem_usa"][:3]
        amostra = ", ".join(Path(x).name for x in quem)
        mais = f' +{r["usado_por"]-len(quem)}' if r["usado_por"] > len(quem) else ""
        risco = ("Mexer aqui pode afetar muita coisa"
                 if r["usado_por"] >= 8 else "Ponto central, mas contido")
        hs_rows += (f'<tr><td class="mono">{esc(r["arquivo"])}</td>'
                    f'<td class="num big">{r["usado_por"]}</td>'
                    f'<td>{esc(risco)}</td>'
                    f'<td class="mono small">{esc(amostra)}{mais}</td></tr>')

    # fora do lugar / acoes
    acoes = []
    for r in d["fora"]:
        acoes.append((r["arquivo"], r["motivo"], r["acao"]))
    for r in d["mortos"]:
        acoes.append((r["arquivo"], r["motivo"], r["acao"]))
    acoes_html = ""
    if acoes:
        for i, (arq, motivo, acao) in enumerate(acoes):
            acoes_html += f'''
      <label class="acao">
        <input type="checkbox" data-arq="{esc(arq)}" data-acao="{esc(acao)}">
        <div>
          <div class="mono arq">{esc(arq)}</div>
          <div class="motivo">{esc(motivo)}</div>
          <div class="reco">Acao sugerida: <b>{esc(acao)}</b></div>
        </div>
      </label>'''
    else:
        acoes_html = '<p class="vazio">Nada fora do lugar. O grafo esta limpo.</p>'

    # ilhas
    if d["ilhas"]:
        ilha_rows = "".join(
            f'<tr><td class="mono">{esc(r["arquivo"])}</td><td>{esc(r["area"])}</td>'
            f'<td class="num">{r["nos"]}</td></tr>' for r in d["ilhas"])
        ilha_html = (f'<table><thead><tr><th>Arquivo</th><th>Area</th>'
                     f'<th class="num">Nos</th></tr></thead><tbody>{ilha_rows}</tbody></table>')
    else:
        ilha_html = ('<p class="vazio">Nenhum arquivo solto de verdade. '
                     'Os unicos "isolados" sao <code>__init__.py</code> vazios, que e normal.</p>')

    # areas bar
    maxa = max(c for _, c in d["areas"]) if d["areas"] else 1
    areas_html = ""
    for nome, c in d["areas"]:
        w = int(100 * c / maxa)
        areas_html += (f'<div class="barrow"><span class="blab">{esc(nome)}</span>'
                       f'<span class="btrack"><span class="bfill" style="width:{w}%"></span></span>'
                       f'<span class="bval">{c}</span></div>')

    saude_html = ""
    for titulo, valor, desc, cls in saude:
        saude_html += (f'<div class="kpi {cls}"><div class="kv">{esc(valor)}</div>'
                       f'<div class="kt">{esc(titulo)}</div>'
                       f'<div class="kd">{esc(desc)}</div></div>')

    return TEMPLATE.format(
        gerado=esc(d["gerado"]), commit=esc(str(d["commit"])[:8]),
        total_arq=d["total_arq"], total_nos=d["total_nos"],
        app_nos=d["app_nos"], test_nos=d["test_nos"], ncomm=d["ncomm"],
        saude=saude_html, hs_rows=hs_rows, acoes=acoes_html,
        ilhas=ilha_html, areas=areas_html,
        n_acoes=len(acoes),
    )


TEMPLATE = """<!doctype html>
<html lang="pt-BR"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Painel de Diagnostico - FlowNC</title>
<style>
:root{{
  --bg:#f6f7f9; --card:#fff; --ink:#1a2230; --muted:#5b6675; --line:#e6e9ee;
  --ok:#1f9d55; --okbg:#e6f6ec; --aviso:#b7791f; --avisobg:#fdf3e0;
  --alerta:#c53030; --alertabg:#fdecec; --accent:#2E6BE6; --accbg:#eaf1fe;
}}
@media (prefers-color-scheme:dark){{
  :root{{--bg:#0f141b; --card:#161d27; --ink:#e8edf4; --muted:#9aa7b6; --line:#232c39;
    --okbg:#12281c; --avisobg:#2a2110; --alertabg:#2a1414; --accbg:#132238;}}
}}
*{{box-sizing:border-box}}
body{{margin:0;background:var(--bg);color:var(--ink);
  font:15px/1.5 -apple-system,Segoe UI,Roboto,Helvetica,Arial,sans-serif;padding:24px}}
.wrap{{max-width:1040px;margin:0 auto}}
h1{{font-size:24px;margin:0 0 2px}} h2{{font-size:17px;margin:0 0 12px}}
.sub{{color:var(--muted);margin:0 0 20px;font-size:13px}}
.card{{background:var(--card);border:1px solid var(--line);border-radius:14px;
  padding:20px;margin-bottom:18px}}
.kpis{{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:12px;margin-bottom:18px}}
.kpi{{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:14px}}
.kpi .kv{{font-size:26px;font-weight:700}} .kpi .kt{{font-weight:600;font-size:13px;margin-top:2px}}
.kpi .kd{{color:var(--muted);font-size:12px;margin-top:4px}}
.kpi.ok{{border-left:4px solid var(--ok)}} .kpi.aviso{{border-left:4px solid var(--aviso)}}
.kpi.alerta{{border-left:4px solid var(--alerta)}}
.strip{{display:grid;grid-template-columns:repeat(auto-fit,minmax(120px,1fr));gap:10px;margin-bottom:6px}}
.stat{{text-align:center}} .stat b{{display:block;font-size:22px}} .stat span{{color:var(--muted);font-size:12px}}
table{{width:100%;border-collapse:collapse;font-size:13px}}
th,td{{text-align:left;padding:8px 10px;border-bottom:1px solid var(--line);vertical-align:top}}
th{{color:var(--muted);font-weight:600;font-size:12px}}
td.num,th.num{{text-align:right;font-variant-numeric:tabular-nums}}
td.big{{font-weight:700;font-size:16px;color:var(--accent)}}
.mono{{font-family:ui-monospace,Consolas,monospace;font-size:12.5px}}
.small{{color:var(--muted)}}
.tag{{display:inline-block;padding:2px 8px;border-radius:999px;font-size:11px;font-weight:600}}
.tag.ok{{background:var(--okbg);color:var(--ok)}}
.hint{{color:var(--muted);font-size:13px;margin:0 0 14px}}
.vazio{{color:var(--muted);font-style:italic;margin:6px 0}}
.acao{{display:flex;gap:12px;align-items:flex-start;padding:12px;border:1px solid var(--line);
  border-radius:10px;margin-bottom:10px;cursor:pointer}}
.acao input{{margin-top:3px;width:18px;height:18px;flex:none}}
.acao .arq{{font-weight:600}} .acao .motivo{{color:var(--muted);font-size:13px;margin:2px 0}}
.acao .reco{{font-size:13px}}
.barrow{{display:flex;align-items:center;gap:10px;margin:6px 0;font-size:13px}}
.blab{{width:180px;flex:none;color:var(--muted)}}
.btrack{{flex:1;background:var(--line);border-radius:6px;height:14px;overflow:hidden}}
.bfill{{display:block;height:100%;background:var(--accent);border-radius:6px}}
.bval{{width:46px;text-align:right;font-variant-numeric:tabular-nums}}
.copybar{{display:flex;gap:10px;align-items:center;margin-top:8px}}
button{{background:var(--accent);color:#fff;border:0;border-radius:8px;padding:9px 16px;
  font-weight:600;cursor:pointer;font-size:13px}}
button:disabled{{opacity:.45;cursor:default}}
.copiado{{color:var(--ok);font-size:13px;font-weight:600;display:none}}
code{{background:var(--accbg);padding:1px 5px;border-radius:5px;font-size:12px}}
.foot{{color:var(--muted);font-size:12px;text-align:center;margin-top:24px}}
</style></head>
<body><div class="wrap">
<h1>Painel de Diagnostico - FlowNC</h1>
<p class="sub">Leitura do grafo de conhecimento (so o codigo do app). Gerado em {gerado} - commit {commit}.</p>

<div class="card">
  <div class="strip">
    <div class="stat"><b>{total_arq}</b><span>arquivos no mapa</span></div>
    <div class="stat"><b>{app_nos}</b><span>pecas do app</span></div>
    <div class="stat"><b>{test_nos}</b><span>pecas de teste</span></div>
    <div class="stat"><b>{ncomm}</b><span>areas detectadas</span></div>
  </div>
</div>

<h2>1. Saude geral</h2>
<div class="kpis">{saude}</div>

<div class="card">
  <h2>2. Limpeza / fora do lugar &nbsp;<span class="tag ok">acionavel</span></h2>
  <p class="hint">Marque o que voce aprova. Clique em "Copiar aprovacao", cole no chat
  e eu aplico + reconstruo o grafo. {n_acoes} item(ns) sugerido(s).
  <br>Obs.: o grafo <b>nao</b> detecta "codigo morto" com seguranca (perde imports
  do tipo <code>modulo.funcao()</code>), entao aqui so entra o que e fato do sistema
  de arquivos.</p>
  {acoes}
  <div class="copybar">
    <button id="btn" disabled>Copiar aprovacao</button>
    <span class="copiado" id="ok">copiado!</span>
  </div>
</div>

<div class="card">
  <h2>3. Pontos de atencao (onde pisar com cuidado)</h2>
  <p class="hint">Nao sao defeitos. Sao os arquivos centrais: quanto mais gente depende
  deles, mais uma mudanca ali se espalha. Bom saber antes de mexer.</p>
  <table><thead><tr><th>Arquivo</th><th class="num">Quem depende</th>
  <th>Leitura</th><th>Exemplos</th></tr></thead><tbody>{hs_rows}</tbody></table>
</div>

<div class="card">
  <h2>4. Arquivos soltos</h2>
  <p class="hint">Ficam no mapa mas nao se ligam a nada. Podem ser codigo morto
  ou pontas soltas para revisar.</p>
  {ilhas}
</div>

<div class="card">
  <h2>5. Areas do sistema (tamanho de cada parte)</h2>
  {areas}
</div>

<p class="foot">Atualizar: <code>graphify . --code-only</code> +
<code>graphify cluster-only .</code> + <code>python tools/graphify_painel.py</code>.
&nbsp;|&nbsp; Tirar foto p/ o acervo: acrescente <code>--foto</code>.<br>
Painel canonico: <code>docs/_canonico/graphify/PAINEL-PADRAO.html</code></p>
</div>
<script>
const boxes=[...document.querySelectorAll('.acao input')];
const btn=document.getElementById('btn'), ok=document.getElementById('ok');
function upd(){{btn.disabled=!boxes.some(b=>b.checked);ok.style.display='none';}}
boxes.forEach(b=>b.addEventListener('change',upd));
btn.addEventListener('click',()=>{{
  const sel=boxes.filter(b=>b.checked)
    .map(b=>`- ${{b.dataset.arq}} -> ${{b.dataset.acao}}`).join('\\n');
  const txt='Aprovo estas acoes de limpeza do grafo (aplique e reconstrua):\\n'+sel;
  navigator.clipboard.writeText(txt).then(()=>{{ok.style.display='inline';}});
}});
</script>
</body></html>"""


def main():
    if not GRAPH.exists():
        raise SystemExit(f"grafo nao encontrado: {GRAPH}. Rode `graphify . --code-only` antes.")
    dados = calcular()
    conteudo = render(dados)
    CANONICO.mkdir(parents=True, exist_ok=True)
    SAIDA.write_text(conteudo, encoding="utf-8")
    print(f"painel canonico atualizado: {SAIDA}")
    if "--foto" in sys.argv:
        FOTOS.mkdir(parents=True, exist_ok=True)
        data = datetime.date.today().isoformat()
        foto = FOTOS / f"{data}-diagnostico.html"
        foto.write_text(conteudo, encoding="utf-8")
        print(f"foto salva no acervo: {foto}")
    print(f"  {dados['total_arq']} arquivos | {dados['total_nos']} nos | "
          f"{len(dados['fora'])+len(dados['mortos'])} acoes | "
          f"{len(dados['ciclos'])} ciclos | {len(dados['ilhas'])} ilhas")


if __name__ == "__main__":
    main()
