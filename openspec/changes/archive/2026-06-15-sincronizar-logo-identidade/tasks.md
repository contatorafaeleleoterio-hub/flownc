## 1. Geração de Assets Gráficos

- [x] 1.1 Executar o script `tools/gera_logo_assets.py` com o interpretador do venv para gerar os novos arquivos de logo e ícone (`logo_flownc.png` e `flownc.ico`).
- [x] 1.2 Confirmar se os arquivos de destino foram criados corretamente no subdiretório `flownc/assets/logo/`.

## 2. Refinamento do Símbolo Vetorial

- [x] 2.1 Refinar o desenho vetorial da marca `flowmark` no arquivo `flownc/ui/icons.py` para alinhar cantos, espessuras e proporções relativas das 3 linhas com o logotipo oficial da marca.
- [x] 2.2 Verificar se o render do símbolo no topo da barra lateral `RailWidget` está desenhando corretamente e sem falhas.

## 3. Logotipo Real na TopBar

- [x] 3.1 Modificar o componente `TopBar` em `flownc/ui/components/top_bar.py` para carregar e exibir `logo_flownc.png` em um QLabel na esquerda, aplicando proporção e altura corretas.
- [x] 3.2 Implementar o fallback seguro na `TopBar` para exibir o texto estático "FlowNC" caso a imagem falhe ao carregar ou esteja ausente.

## 4. Sincronização do Mockup

- [x] 4.1 Modificar o mockup aprovado `mockups/painel_final_aprovado.html` para incorporar o logotipo em imagem e refletir o banner de alteração externa do editor.

## 5. Verificação e Testes

- [x] 5.1 Executar a suíte de testes `pytest` no ambiente virtual para validar que os testes da UI e da janela principal continuem passando.
- [x] 5.2 Rodar analisadores estáticos `ruff` e `mypy` no diretório `flownc` para atestar a qualidade e conformidade de estilo do código.
