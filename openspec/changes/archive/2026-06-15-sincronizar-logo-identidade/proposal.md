## Why

Sincronizar os elementos visuais de identidade do FlowNC (símbolo no rail e logo no topo) com a identidade visual refinada e o mockup aprovado. Isso garante consistência de marca no executável e nos templates visuais.

## What Changes

- Ajustar o desenho vetorial `flowmark` em `flownc/ui/icons.py` para se alinhar ao desenho da nova logo oficial.
- Atualizar a `TopBar` global em `flownc/ui/components/top_bar.py` para exibir a logo em imagem transparente `logo_flownc.png` ao invés de texto puro.
- Sincronizar o mockup final aprovado `mockups/painel_final_aprovado.html` para alinhar com o logotipo e refletir o banner de alteração externa do editor.
- Executar e garantir a geração correta de assets gráficos (PNG e ICO) via `tools/gera_logo_assets.py`.

## Capabilities

### New Capabilities

*(Nenhuma nova capacidade técnica de negócios está sendo introduzida)*

### Modified Capabilities

- `topo-global-configuracao`: A TopBar global SHALL exibir o logotipo da marca utilizando a imagem `logo_flownc.png` recortada e transparente em vez de texto estático puro.
- `rail-navegacao-4-telas`: O topo do painel lateral (`RailWidget`) SHALL exibir a marca vetorial simplificada (`flowmark`) ajustada em harmonia com a nova identidade visual.

## Impact

- `flownc/ui/icons.py` (ajuste vetorial do `flowmark`)
- `flownc/ui/components/top_bar.py` (carregamento e exibição de `logo_flownc.png`)
- `mockups/painel_final_aprovado.html` (sincronização visual)
- `flownc/assets/logo/` (diretório de destino dos assets gerados)
- `tools/gera_logo_assets.py` (execução do script de geração de imagens)
