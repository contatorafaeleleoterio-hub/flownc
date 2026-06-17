## Context

A identidade visual e os elementos de marca do app precisam estar em total sincronia com o mockup aprovado. Atualmente, a barra de topo (`TopBar`) exibe o nome "FlowNC" como texto puro, enquanto o painel lateral (`RailWidget`) renderiza um ícone vetorial `flowmark` que precisa de ajustes finos para corresponder perfeitamente ao logotipo da marca.

## Goals / Non-Goals

**Goals:**
- Atualizar o desenho vetorial `flowmark` in `ui/icons.py` para refletir de forma precisa a geometria e proporções da nova logo.
- Modificar o componente `TopBar` para carregar e exibir a imagem da logo oficial (`logo_flownc.png`) com fundo transparente a partir do subdiretório de assets.
- Implementar um mecanismo de fallback textual na `TopBar` caso o arquivo de imagem não seja encontrado.
- Atualizar o mockup HTML `mockups/painel_final_aprovado.html` para refletir as imagens e logos corretas, alinhando-se ao app.
- Executar o script `tools/gera_logo_assets.py` para garantir que todos os assets de imagem sejam processados da origem e escritos nos locais corretos de assets.

**Non-Goals:**
- Alterar as funcionalidades da `TopBar` ou do menu de navegação lateral.
- Redefinir as cores principais do sistema (o laranja e tons de escuro já estão consolidados).

## Decisions

- **Decisão 1: Fallback seguro na TopBar**: A `TopBar` tentará carregar o pixmap da logo da pasta de assets (`assets/logo/logo_flownc.png`). Caso o arquivo esteja ausente ou ocorra falha de leitura, o componente exibirá um texto estilizado "FlowNC" (fallback).
- **Decisão 2: Alinhamento das linhas do `flowmark`**: O desenho do `flowmark` em `ui/icons.py` é baseado em três traços horizontais paralelos alinhados à direita. Ajustaremos as proporções relativas e o espaçamento vertical para obtermos harmonia visual em resoluções pequenas (16px a 32px).
- **Decisão 3: Mockup de referência**: O arquivo `painel_final_aprovado.html` será atualizado para refletir o logotipo da marca de modo que desenvolvedores futuros vejam o contrato visual exato.

## Risks / Trade-offs

- **[Risco]** Ausência da imagem no executável compilado.
  - **[Mitigação]** Garantir que o script do PyInstaller (`FlowNC.spec` e `FlowNC-portatil.spec`) inclua a pasta `assets/` na compilação do executável final.
- **[Risco]** Erros de redimensionamento e distorção da logo na TopBar.
  - **[Mitigação]** Fixar a altura máxima do contêiner da logo na `TopBar` e manter o redimensionamento mantendo o aspect-ratio da imagem.
