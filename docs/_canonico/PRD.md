# PRD

## Resumo

FlowNC é um app desktop Windows para edição em lote de programas CNC: substituição de códigos por regras (origem → destino), inserção de blocos, **renomeação de programas**, edição manual por arquivo num editor integrado, conferência com números reais e publicação segura **in-place (sem backup), atômica e com dupla conferência SHA-256**. O design de referência é o mockup aprovado `mockups/painel_final_aprovado.html`; qualquer layout anterior (incluindo o v2) está descartado. A descrição completa de telas, fluxos e regras está em `docs/CONTEXTO-IA.md` (fonte central).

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

## Dinâmica de UI (mockup v4)

- **Navegação por 4 telas fixas** numa barra lateral (rail): **Lote · Editor · Códigos · Histórico**. O item ativo tem filete laranja; o Editor ganha bolinha laranja quando há alteração não salva.
- **Topo global** enxuto (visível em todas as telas): marca **FlowNC · Editor de Lotes** + botão **🛈 Anotações**. A configuração ("receita") mora no painel "Editar Lote"; não há chip de backup (o app não usa backup).
- **Tela Lote (principal):** duas colunas — **Programas** (lista com checkbox, `✎ Abrir`, `✕`, arrastar-e-soltar; botão "+ Adicionar" em azul da marca) e **Lote de edições** (compositor com **três abas: "Trocar código" / "➕ Inserir bloco" / "✎ Renomear programa"** e um único `+ Adicionar ao lote`; cartões numerados com editar/duplicar/excluir; CTA laranja **"Conferir lote →"**).
- **Conferência → Publicação:** o modal "Conferência do lote — números reais" varre os arquivos e mostra o que mudaria, inclui o resumo de renomeações e **bloqueia a publicação em caso de nome repetido** (nada grava); a publicação grava **in-place (sem backup)** + dupla conferência SHA-256 e renomeia em duas fases, com barra de progresso.
- **Tela Editor:** ajustes finos por arquivo; localizador com **contagem automática** (sem botão de varredura), substituir todos / um a um, inserir bloco, salvar direto (com Desfazer) e "Salvar como…".
- **Tela Códigos:** biblioteca código + descrição (com bloco opcional = modelo reutilizável), que alimenta todos os dropdowns.
- **Tela Histórico:** uma linha por publicação (quando, edições, programas, renomeações). É só **registro** — sem backup nem "restaurar".

## Decisões funcionais consolidadas

- A ação separada `Retirar` foi **descartada**: remoção de código é feita por substituição-por-vazio dentro do mesmo fluxo de regras.
- Remoção que esvazia a linha apaga a linha; espaços remanescentes são normalizados.

## Estado

Interface v4 portada para o app e **aprovada pelo Mestre**; EXE portátil gerado. **Renomear programa implementado e aprovado (2026-06-15)** — change OpenSpec `renomear-programa-lote` arquivada; 203 testes verdes, mypy/ruff limpos. Estado vivo em `PLAN.md` (raiz) e `HANDOFF.md`.
