## Why

Na indústria, guardar um backup dos originais **dentro do app** é redundante: os programas enviados
para a fábrica já têm cópia no PC dos programadores (a fonte de verdade). Manter a pasta de backup,
a escolha de pasta antes de executar, a cópia dos originais na publicação e o "Restaurar originais"
no Histórico adiciona passos, telas e estados que o operador não usa — e dá uma falsa ideia de que o
app é o lugar de versionar arquivos. O Mestre decidiu **remover o backup por completo**.

A segurança real da gravação **permanece**: `core/inplace_save` continua gravando de forma **atômica
+ conferência dupla SHA-256** (o arquivo nunca fica corrompido/parcial). O que sai é apenas a **cópia
extra dos originais** e tudo que depende dela.

## What Changes

- **BREAKING:** **remover totalmente o backup** do app:
  - Tela Lote: remover o controle "Definir pasta de backup" e a guarda que abre o seletor de pasta
    ao clicar em "Conferir lote →".
  - Conferência: remover a linha "🛡 Ao publicar: originais vão para …" e o botão "Mudar pasta".
  - Publicação: remover a cópia dos originais para a pasta de backup; o `PublicacaoEntrada` perde o
    campo `backup`; a tela de sucesso e a de erro deixam de citar backup.
  - Histórico: remover o caminho de backup da linha e **remover o botão "↩ Restaurar originais"**
    (sem backup não há de onde restaurar).
  - Estado/persistência: remover `_backup_dir`, `_escolher_backup` e a persistência de `backup_dir`
    em settings no `main_window`.
- A gravação segue **atômica + SHA-256** (inplace_save intocado) — sem backup, sem "desfazer publicar"
  dentro do app.

## Capabilities

### Removed Capabilities
- `backup-antes-de-executar`: a pasta de backup, o estado "não configurado" e a guarda ao executar
  deixam de existir.

### Modified Capabilities
- `tela-historico-restauracao`: a linha do histórico não mostra mais backup; o botão "↩ Restaurar
  originais" é removido (passa a ser só um registro cronológico das publicações).
- `modal-conferencia-numeros-reais`: remove a "Linha de backup no modal" (e o trocar-pasta).
- `modal-publicacao-progresso`: a publicação não copia originais para backup; as telas de resultado e
  de erro não citam backup; a garantia anti-corrupção passa a ser só a escrita atômica + SHA-256.

## Impact

- **Código:** `flownc/ui/screens/lote_screen.py` (remover controle de backup + sinal), `flownc/ui/main_window.py`
  (remover `_backup_dir`/`_escolher_backup`/guarda/persistência), `flownc/ui/modals/conferencia_modal.py`
  (remover linha + `backup_dir` + `trocar_backup_solicitado`/`atualizar_backup`),
  `flownc/ui/modals/publicacao_modal.py` (remover cópia de backup, campo `backup`, textos),
  `flownc/ui/screens/historico_screen.py` (remover backup da linha + botão "Restaurar" + `restaurar_solicitado`).
- **Núcleo:** `core/inplace_save` **não muda** (atômico + SHA-256). `core/publisher.py` (fluxo CLI legado)
  fica fora do escopo desta change.
- **Testes:** `flownc/tests/test_ui_smoke.py` (remover testes de guarda/controle de backup; ajustar
  conferência/publicação/histórico para o `PublicacaoEntrada` sem `backup`).
- **Contrato visual:** evolui o mockup v4 e `docs/CONTEXTO-IA.md` (sem backup em Lote/Conferência/
  Publicação/Histórico) — atualizar no follow-up visual.
- **Trade-off aceito pelo Mestre:** sem "↩ Restaurar originais" no app — a recuperação passa a ser
  responsabilidade do backup dos programadores (fora do app).
