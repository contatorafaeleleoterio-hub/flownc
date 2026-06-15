# FlowNC

Entrada única da documentação do projeto.

## O que é

FlowNC é o app desktop Windows para edição em lote de programas CNC: substituições controladas por regras, inserção de blocos, **renomeação de programas**, editor por arquivo, conferência com números reais e gravação **in-place segura (sem backup): atômica + dupla SHA-256**. Design de referência: `mockups/painel_final_aprovado.html` (o v4 aprovado).

## Onde estamos

- O código vive na pasta `flownc/`.
- A pasta-raiz do projeto continua `Sistema_verificador_codigos_cnc/` por decisão consciente, para não quebrar referências externas e memória operacional já existente.
- **Interface v4 portada e aprovada**; **Renomear programa implementado e aprovado (2026-06-15)**; EXE portátil gerado.
- Baseline técnica: `203 passed` no venv `flownc/.venv` (PySide6 6.11.1), congelado em `requirements.lock`; mypy/ruff limpos.

## Para cada assunto, leia

- **Contexto central do produto (4 telas, fluxos, regras): `docs/CONTEXTO-IA.md`** ★
- Decisões travadas do produto, design e rebrand: `docs/DECISOES.md`
- Dinâmica do produto e interface final (mockup v4): `docs/PRODUTO.md`
- Especificação formal enxuta: `docs/PRD.md`
- Monetização e página de vendas: `docs/MONETIZACAO.md` · `docs/PAGINA-DE-VENDAS.md`
- Plano de execução vivo: `PLAN.md` (raiz) · estado entre sessões: `HANDOFF.md` (raiz)
- Histórico de mudanças relevantes: `docs/CHANGELOG.md`

## Como rodar

```powershell
cd flownc
.\.venv\Scripts\python.exe main.py
.\.venv\Scripts\python.exe -m pytest -q
powershell -ExecutionPolicy Bypass -File build_exe.ps1
```

## Build portátil

O build gera `dist/FlowNC/FlowNC.exe`. O `dist` antigo fica preservado apenas até o smoke test do novo executável.
