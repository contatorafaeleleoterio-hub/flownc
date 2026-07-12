# PRD

## Resumo

FlowNC é um **Editor CNC** desktop Windows especializado em **edição em lote** de programas: substituição de códigos por regras (origem → destino), inserção de blocos, **renomeação de programas**, edição manual por arquivo num editor integrado, conferência com números reais e publicação segura **in-place (sem backup), atômica e com dupla conferência SHA-256**. O **contrato visual** é o HTML `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html` — que **é a própria interface executável do app** (carregado no QWebEngine), não um desenho de referência a reproduzir noutra tecnologia (tokens/componentes em `docs/_canonico/03-DESIGN-SYSTEM.html`). Este PRD trata de **o quê** o produto faz; o **como** a interface se organiza está definido no mockup-contrato (aprovado) — este documento não o represcreve.

## Escopo atual validado

- Motor de substituição seguro com testes automatizados (boundary CNC: `M8` ≠ `M80`).
- Leitura e escrita preservando encoding/BOM/EOL e estrutura do arquivo.
- Editor integrado por arquivo (estilo Bloco de Notas): localizador com varredura/contagem, navegação i/N, substituir todos / um a um, salvamento in-place atômico com conferência SHA-256.
- Varredura, validação de lote e publicação segura **in-place, sem backup**, com troca atômica (`core/scan.py`, `core/batch.py`, `core/publisher.py`, `core/inplace_save.py`).
- **Renomear programa** como 3º tipo de edição: muda o nome do arquivo no disco em duas fases (`core/rename_file.py`), 1 por vez, com auto-incremento.
- Presets, biblioteca e configurações persistidas em JSON.
- GUI PySide6 funcional para operação local; EXE portátil onedir para Windows.

## Requisitos permanentes

- Segurança **sem backup**: gravação atômica + dupla conferência SHA-256 (o arquivo nunca fica parcial); a fonte de verdade dos originais é o PC do programador. O editor por arquivo também salva direto (com Desfazer).
- Operação rastreável por log.
- Validação forte antes de salvar/publicar.
- Comportamento previsível para zero ocorrências, conflitos e batchs mistos.

## Interface

O **contrato visual** é o mockup **`docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html`** (tokens em `docs/_canonico/03-DESIGN-SYSTEM.html`). Telas, layout e distribuição das áreas **estão definidos nesse mockup**, não aqui. As capacidades de cada área (edição em lote, editor por arquivo, biblioteca/códigos, histórico, verificação) estão descritas pelos requisitos e decisões funcionais deste documento; **como** elas se distribuem na interface segue o mockup-contrato.

> **A interface real é esse HTML, executável:** o app carrega `01-PAINEL-CONTRATO-VISUAL.html` dentro de uma janela PySide6 (QWebEngine) e o liga ao Python pela ponte `flownc/ui/web_bridge.py`. Mexer na interface = editar esse HTML (e, se precisar de lógica nova, a ponte). Detalhe técnico em `07-ARQUITETURA.md`; comportamento em `09-GUIA-INTERACOES.md`.

## Decisões funcionais consolidadas

- A ação separada `Retirar` foi **descartada**: remoção de código é feita por substituição-por-vazio dentro do mesmo fluxo de regras.
- Remoção que esvazia a linha apaga a linha; espaços remanescentes são normalizados.

## Não-objetivos (escopo negativo)

No escopo atual o FlowNC **NÃO**: transmite/executa programa na máquina (sem DNC) · calcula parâmetros de corte (futuro) · faz backplot 2D/3D · converte entre dialetos · valida geometria/colisão real (a verificação é **textual/estrutural**, não cinemática) · opera em nuvem ou multiusuário · interpreta macros/variáveis (`#100`, `R1`) como lógica (trata como texto).

## Personas

- **P1 — Operador/Preparador (primário):** chão de fábrica, pouca afinidade com software; quer padronizar lote rápido sem errar; precisa enxergar "o que vai acontecer antes de acontecer".
- **P2 — Programador (avançado):** padroniza saída de CAM; quer **reusar** configurações entre jobs e auditar em lote.
- **P3 — Gestor/Proprietário (decisor):** mede produtividade e refugo; quer rastreabilidade e ganho mensurável.

## Riscos e mitigações

| Risco | Impacto | Mitigação |
|-------|---------|-----------|
| Corrupção de arquivo na gravação | 🔴 Crítico | gravação atômica + dupla conferência SHA-256 (sem backup) |
| Match incorreto por borda CNC (`M09`/`M091`) | 🔴 Crítico | `matcher.py` com bateria de testes dedicada |
| Perda de fidelidade (encoding/EOL trocados) | Alto | preservação + testes de round-trip byte a byte |
| UI trava em lote grande | Médio | processamento fora da thread de UI + progresso |
| Diversidade de dialetos subestimada | Médio | MVP só Fanuc/ISO; engine parametrizável |
| Publicar sem conferir (erro humano) | Alto | máquina de estado invalida a conferência ao editar |
| Ausência de backup deixa erro irreversível | Médio | "Desfazer" no editor + Histórico + verificação SHA-256 (decisão de produto) |

## Métricas de sucesso (mensuráveis)

- **M-01** tempo de preparo de um lote ≥ **80%** menor que o manual (baseline em ≥ 3 jobs reais).
- **M-02** zero edição manual arquivo-a-arquivo nas tarefas em lote suportadas.
- **M-03** zero corrupção; 100% das falhas isoladas reportadas.
- **M-04** retrabalho pós-publicação reduzido por job (registrar no Histórico).
- **M-05** 100% dos arquivos do escopo passam na verificação após o preparo.
- **M-06** toda publicação confirma integridade por SHA-256.

## Estado

App funcional **aprovado pelo Mestre**; EXE portátil gerado. **Renomear programa implementado e aprovado (2026-06-15)** — change OpenSpec `renomear-programa-lote` arquivada; 203 testes verdes, mypy/ruff limpos. Estado vivo em `PLAN.md` (raiz) e `HANDOFF.md`.
