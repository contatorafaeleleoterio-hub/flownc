"""Camada de verificacao/notificacao do FlowNC — mantem o projeto limpo.

Roda checagens rapidas e imprime um relatorio. Sai com codigo != 0 se houver
ERRO bloqueante (usado como porteiro antes do build do .exe).

Uso:
    flownc\\.venv\\Scripts\\python.exe tools\\verificar_projeto.py

Checagens:
  1. .exe: existe APENAS um destino de entrega (flownc/dist/FlowNC). Qualquer
     outra pasta dist/ ou .exe solto fora dela = ERRO (risco de duplicata).
  2. Contrato visual nao pode estar modificado-sem-commit antes de buildar.
  3. HTML embutido no build = mesmo numero de linhas do contrato fonte.
  4. Documentos de plano CONCLUIDOS com 'Remover ate:' vencido = AVISO p/ arquivar.
  5. .exe desatualizado: se houver commits novos em flownc/ ou no contrato visual
     depois da data do FlowNC.exe, AVISA para gerar um novo build (>=3 commits ou
     contrato tocado = sugestao forte) e lembra de publicar no GitHub Releases.
"""
from __future__ import annotations

import datetime as _dt
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CANONICAL_DIST = ROOT / "flownc" / "dist" / "FlowNC"
CONTRACT = ROOT / "docs" / "_canonico" / "01-PAINEL-CONTRATO-VISUAL.html"
EMBEDDED = CANONICAL_DIST / "_internal" / "docs" / "_canonico" / "01-PAINEL-CONTRATO-VISUAL.html"

erros: list[str] = []
avisos: list[str] = []


def _hoje() -> _dt.date:
    # Data fixa via git nao e necessaria; usamos a data do sistema do build.
    return _dt.date.today()


def check_exe_unico() -> None:
    """So pode existir .exe dentro da pasta canonica de entrega."""
    for exe in ROOT.rglob("FlowNC*.exe"):
        s = str(exe)
        if "_arquivado" in s or f"{Path('build')}" in s.split(str(ROOT))[-1].split("\\")[1:2]:
            continue
        if "build" in exe.parts and "dist" not in exe.parts:
            continue  # artefato intermediario do PyInstaller
        try:
            exe.relative_to(CANONICAL_DIST)
        except ValueError:
            erros.append(
                f".exe fora do local unico: {exe}\n"
                f"   -> So pode existir em {CANONICAL_DIST}. Apague esse."
            )


def check_dist_duplicado() -> None:
    """Nenhuma pasta 'dist' alem da canonica (ex.: dist/ na raiz, dist-onefile)."""
    for d in ROOT.rglob("dist*"):
        if not d.is_dir() or "_arquivado" in str(d):
            continue
        if any(ignored in d.parts for ignored in ("node_modules", ".venv", ".agents", ".gemini", ".claude", ".git")):
            continue
        if d.resolve() == (ROOT / "flownc" / "dist").resolve():
            continue
        if d.name == "dist" or d.name.startswith("dist-"):
            erros.append(
                f"Pasta de distribuicao duplicada: {d}\n"
                f"   -> Apague. Destino unico = flownc/dist/FlowNC."
            )


def check_contrato_commitado() -> None:
    try:
        out = subprocess.run(
            ["git", "status", "--short", "--", str(CONTRACT.relative_to(ROOT))],
            cwd=ROOT, capture_output=True, text=True, timeout=30,
        ).stdout.strip()
    except Exception as exc:  # noqa: BLE001
        avisos.append(f"Nao foi possivel checar git status: {exc}")
        return
    if out:
        erros.append(
            "Contrato visual com alteracoes NAO commitadas — nao buildar assim.\n"
            "   -> Faca commit do 01-PAINEL-CONTRATO-VISUAL.html antes do build."
        )


def check_html_embutido() -> None:
    if not EMBEDDED.exists():
        avisos.append("Build ainda nao gerado (sem HTML embutido) — ok antes do 1o build.")
        return
    src = CONTRACT.read_text(encoding="utf-8", errors="ignore").count("\n")
    emb = EMBEDDED.read_text(encoding="utf-8", errors="ignore").count("\n")
    if src != emb:
        erros.append(
            f"HTML embutido DESATUALIZADO: contrato={src} linhas, embutido={emb} linhas.\n"
            "   -> Rebuild a partir do contrato atual."
        )


def check_exe_desatualizado() -> None:
    """Sugere novo build quando o codigo andou depois do ultimo .exe gerado.

    Regra: conta commits que tocaram flownc/ ou o contrato visual APOS a data
    do FlowNC.exe. Contrato tocado ou >=3 commits = sugestao forte de build
    (+ lembrete de publicar o zip novo no GitHub Releases, senao o site
    continua entregando a versao antiga).
    """
    exe = CANONICAL_DIST / "FlowNC.exe"
    if not exe.exists():
        return  # sem build ainda; check_html_embutido ja cobre esse caso
    mtime = _dt.datetime.fromtimestamp(exe.stat().st_mtime).isoformat()
    try:
        out = subprocess.run(
            ["git", "log", "--oneline", f"--since={mtime}",
             "--", "flownc", "docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html"],
            cwd=ROOT, capture_output=True, text=True, timeout=30,
        ).stdout.strip()
    except Exception as exc:  # noqa: BLE001
        avisos.append(f"Nao foi possivel checar commits pos-build: {exc}")
        return
    commits = [ln for ln in out.splitlines() if ln.strip()]
    if not commits:
        return
    try:
        contrato_tocado = bool(subprocess.run(
            ["git", "log", "--oneline", f"--since={mtime}",
             "--", "docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html"],
            cwd=ROOT, capture_output=True, text=True, timeout=30,
        ).stdout.strip())
    except Exception:  # noqa: BLE001
        contrato_tocado = False
    n = len(commits)
    if contrato_tocado or n >= 3:
        avisos.append(
            f".exe DESATUALIZADO: {n} commit(s) em flownc/ ou no contrato apos o build"
            f"{' (contrato visual tocado!)' if contrato_tocado else ''}.\n"
            "   -> Sugerido: gerar novo .exe (PROTOCOLO-DE-BUILD-EXE.md) e, se for\n"
            "      versao de entrega, publicar o zip novo no GitHub Releases —\n"
            "      senao o site continua distribuindo a versao antiga."
        )
    else:
        avisos.append(
            f".exe atras do codigo: {n} commit(s) apos o build (limite p/ sugerir = 3).\n"
            "   -> Sem urgencia; acumule o ciclo e builde ao fechar o pacote."
        )


def check_planos_vencidos() -> None:
    pat = re.compile(r"Remover at[eé]:\s*(\d{4}-\d{2}-\d{2})", re.IGNORECASE)
    alvos = list(ROOT.glob("*.md")) + list((ROOT / "docs" / "PLANEJAMENTO").rglob("*.md"))
    hoje = _hoje()
    for md in alvos:
        try:
            txt = md.read_text(encoding="utf-8", errors="ignore")
        except Exception:  # noqa: BLE001
            continue
        m = pat.search(txt)
        if not m:
            continue
        try:
            prazo = _dt.date.fromisoformat(m.group(1))
        except ValueError:
            continue
        if prazo <= hoje:
            avisos.append(
                f"Plano vencido p/ arquivar: {md.relative_to(ROOT)} (Remover ate {prazo})\n"
                "   -> git mv para docs/_arquivo/AAAA-MM-DD/."
            )


def main() -> int:
    check_exe_unico()
    check_dist_duplicado()
    check_contrato_commitado()
    check_html_embutido()
    check_exe_desatualizado()
    check_planos_vencidos()

    print("=" * 60)
    print("VERIFICACAO DE ORGANIZACAO — FlowNC")
    print("=" * 60)
    if not erros and not avisos:
        print("OK — projeto limpo, nenhum problema encontrado.")
        return 0
    if erros:
        print(f"\n[ERROS BLOQUEANTES] ({len(erros)}):")
        for e in erros:
            print(f" - {e}")
    if avisos:
        print(f"\n[AVISOS] ({len(avisos)}):")
        for a in avisos:
            print(f" - {a}")
    print()
    return 1 if erros else 0


if __name__ == "__main__":
    sys.exit(main())
