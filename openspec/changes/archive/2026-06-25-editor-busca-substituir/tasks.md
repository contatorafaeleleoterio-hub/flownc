## 1. Reprodução de Bugs e Ajustes Físicos

- [x] 1.1 Analisar e anotar o comportamento de reprodução dos bugs I11 e I1
- [x] 1.2 Corrigir o transbordamento do aviso (`self.previa`) no diálogo `_InserirBlocoDialog` de `flownc/ui/editor_panel.py` aplicando altura fixa na box de preview e ativando `wordWrap` de forma correta

## 2. Redesenho UI do EditorPanel

- [x] 2.1 Criar a barra superior acima da caixa do editor de texto e reposicionar o botão de Salvar (`EdSave`) e o botão de Inserir bloco (`EdInsertBtn`)
- [x] 2.2 Redesenhar a barra de busca unificando Localizar e Substituir em linha única compacta e remover o botão "Um a um" antigo e a `_StepBar` obsoleta do layout
- [x] 2.3 Implementar a ação do novo botão de "Substituir" na barra compacta que substitui a ocorrência corrente em foco e avança automaticamente para a próxima ocorrência
- [x] 2.4 Ajustar o contraste do realce e as regras de estilização da nova barra única no QSS `flownc/ui/style.qss`

## 3. Testes, Qualidade e Validação

- [x] 3.1 Atualizar a suíte de testes smoke em `flownc/tests/test_ui_smoke.py` para refletir as mudanças do redesenho (remoção do botão "Um a um" e novo layout da toolbar)
- [x] 3.2 Executar os testes, ruff e mypy para garantir que tudo está verde e sem regressões
