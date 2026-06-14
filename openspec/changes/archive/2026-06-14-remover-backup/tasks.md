## 1. Tela Lote (lote_screen.py)

- [x] 1.1 Remover `_btn_backup`, `set_backup_path`, `backup_dir()` e o sinal `backup_solicitado` da `LoteScreen`
- [x] 1.2 Remover o estilo `#BackupCtl` de `ui/style.qss`

## 2. main_window.py

- [x] 2.1 Remover `_backup_dir`, `_escolher_backup`, `_persistir_backup` e a leitura de `settings.backup_dir` em `_load_state`
- [x] 2.2 Remover a guarda de backup em `_on_conferir` (abre a conferência direto) e o `_on_trocar_backup_modal`
- [x] 2.3 Remover o wiring `self._lote.backup_solicitado` e qualquer ligação de restauração do Histórico; `ConferenciaModal`/`PublicacaoModal` deixam de receber `backup_dir`

## 3. Conferência (conferencia_modal.py)

- [x] 3.1 Remover o parâmetro `backup_dir`, a "linha de backup", o botão "Mudar pasta", o sinal `trocar_backup_solicitado` e o método `atualizar_backup`

## 4. Publicação (publicacao_modal.py)

- [x] 4.1 Em `_publicar`, remover a criação de `backup_folder` e o `shutil.copy2` dos originais (manter `salvar_no_lugar` atômico + SHA-256)
- [x] 4.2 Remover o campo `backup` de `PublicacaoEntrada` e o parâmetro `backup_dir` do modal
- [x] 4.3 Tirar as menções a backup da tela de sucesso e da tela de erro

## 5. Histórico (historico_screen.py)

- [x] 5.1 Remover o trecho "· backup …" da linha e a menção a backup no estado vazio
- [x] 5.2 Remover o botão "↩ Restaurar originais", `_backup_existe`, `_on_restaurar` e o sinal `restaurar_solicitado`

## 6. Testes e verificação

- [x] 6.1 Atualizar `test_ui_smoke.py`: remover testes de guarda/controle de backup; `PublicacaoEntrada` sem `backup`; conferência/publicação/histórico sem `backup_dir`
- [x] 6.2 Rodar pytest (venv `flownc/.venv`), mypy e ruff — zero regressões
- [x] 6.3 Smoke manual: montar lote, conferir (sem pedir backup), publicar (sucesso sem citar backup), abrir Histórico (linha sem backup, sem botão restaurar)
