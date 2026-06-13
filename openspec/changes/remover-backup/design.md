## Context

O backup nasceu como rede de segurança: a publicação copiava cada original para
`<backup_dir>/_backup_orig_<timestamp>/` antes de gravar in-place, e o Histórico oferecia
"↩ Restaurar originais" a partir dessa pasta. A escrita em si já é segura sem isso —
`core/inplace_save.salvar_no_lugar` grava de forma atômica (tmp + `os.replace`) com **conferência
dupla SHA-256**. O backup era a camada extra de "desfazer", que o Mestre considera redundante na
oficina (os programadores mantêm a cópia-mestre). Esta change remove o backup de ponta a ponta,
preservando a escrita atômica.

## Goals / Non-Goals

**Goals:**
- Remover backup da UI (Lote, Conferência, Publicação, Histórico) e do estado do `main_window`.
- Remover a cópia de originais na publicação e o campo `backup` do `PublicacaoEntrada`.
- Remover "↩ Restaurar originais" do Histórico (e o sinal/wiring de restauração).
- Manter a gravação atômica + SHA-256 (sem regressão de segurança de corrupção).

**Non-Goals:**
- Não mexer em `core/inplace_save` (a garantia anti-corrupção permanece).
- Não mexer no fluxo CLI legado `core/publisher.py`.
- Não migrar dados nem remover o campo `backup_dir` do `settings_store` (fica inerte).
- Não atualizar mockup/`CONTEXTO-IA` aqui (follow-up visual).

## Decisions

**1. Publicação grava sem cópia de backup.**
Em `publicacao_modal._publicar`, remover o bloco `backup_folder.mkdir` + `shutil.copy2`; manter
`salvar_no_lugar` (atômico + SHA-256). `PublicacaoEntrada` perde `backup`; a tela de sucesso mostra
"gravado em N programas · conferência dupla OK" (sem linha de backup); a tela de erro mostra só a
mensagem (sem "backup preservado").

**2. Conferência sem linha de backup.**
`ConferenciaModal` perde o parâmetro `backup_dir`, a "linha de backup", o botão "Mudar pasta", o
sinal `trocar_backup_solicitado` e `atualizar_backup`. O `main_window` para de passar `backup_dir` e
de ligar a troca.

**3. Tela Lote sem controle de backup.**
`LoteScreen` perde `_btn_backup`, `set_backup_path`, `backup_dir()` e o sinal `backup_solicitado`.
O CTA "Conferir lote →" volta a depender só de edições/programas (sem guarda de backup).

**4. `main_window` sem estado de backup.**
Remover `_backup_dir`, `_escolher_backup`, `_persistir_backup`, a guarda em `_on_conferir`, o
`_on_trocar_backup_modal` e a leitura de `settings.backup_dir`. `_on_conferir` abre a conferência
direto quando há edições/programas válidos.

**5. Histórico vira registro cronológico.**
`HistoricoScreen` remove o trecho "· backup …" da linha, o botão "Restaurar originais",
`_backup_existe`, `_on_restaurar` e o sinal `restaurar_solicitado`. O estado vazio deixa de citar
backup. O `main_window` remove qualquer wiring de restauração.

## Risks / Trade-offs

- **Sem "desfazer publicar" no app** → aceito pelo Mestre; a recuperação fica com o backup dos
  programadores. A escrita atômica + SHA-256 evita corrupção, mas não reverte uma troca aplicada.
- **`PublicacaoEntrada.backup` removido** → quebra qualquer leitura desse campo; ajustar Histórico e
  testes na mesma change.
- **Quatro capacidades tocadas** (uma removida, três modificadas) → manter os deltas de spec
  coerentes; aplicar/arquivar numa tacada só.

## Migration Plan

Sem dado persistido novo. Publicações antigas no Histórico (em memória de sessão) não existem entre
execuções, então não há registro com `backup` a migrar. `settings.backup_dir` antigo fica no disco,
inerte. Rollback = reverter o commit.

## Open Questions

- Remover de vez o campo `backup_dir` do `settings_store` num follow-up de limpeza? (Aqui fica
  inerte para não mexer no schema de settings.)
