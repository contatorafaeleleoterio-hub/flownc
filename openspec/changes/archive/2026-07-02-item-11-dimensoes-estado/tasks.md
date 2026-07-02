## 1. Documentação canônica

- [x] 1.1 Adicionar em `07-ARQUITETURA.md` a **matriz das 4 dimensões ortogonais** (Seleção / Alterações / Execução / Validação) com: onde vive cada uma, indicador, e a regra de que a agregação por programa é derivada.
- [x] 1.2 Registrar as decisões do Mestre: "possui avisos" = agregação derivada (sem campo próprio); "executando" = só-visual (publish síncrono); "parcial" = derivado de `aplicadas < total`.

## 2. Testes de ortogonalidade (estado JSON, não render)

- [x] 2.1 Marcar um programa (`selectProgram`) NÃO cria chips e NÃO preenche `execucao`.
- [x] 2.2 Criar uma alteração (`createEdit`) NÃO altera `selectedProgramIds`.
- [x] 2.3 Executar (`publish`) NÃO muda `selectedProgramIds` — só preenche `execucao`. (Obs.: no sucesso o backend consome as alterações via `_reset_edits` — decisão de produto, não mistura de dimensões.)
- [x] 2.4 "Possui avisos" do programa = contagem dos chips com `status` de atenção, computada na hora (bate com `summary.warnings`); nenhum campo `temAvisos` existe no estado.
- [x] 2.5 "Parcial" é derivável: `execucao.aplicadas < execucao.total` quando há alteração `nao_encontrada` junto de uma aplicável.

## 3. Verificação

- [x] 3.1 `flownc/.venv/Scripts/python.exe -m pytest` (verde, zero regressão sobre os 240 atuais).
- [x] 3.2 `ruff` e `mypy` no core/ponte sem novos erros.
