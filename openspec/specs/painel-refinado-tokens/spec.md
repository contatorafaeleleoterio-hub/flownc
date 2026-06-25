# painel-refinado-tokens Specification

## Purpose
TBD - created by archiving change portar-painel-refinado-app. Update Purpose after archive.
## Requirements
### Requirement: Tokens de design portados do mockup refinado

O app SHALL usar, em `flownc/ui/theme.py` e `flownc/ui/style.qss`, os tokens de design do mockup refinado (`docs/operacional/refino-painel/mockup-refinado.html`, tema claro operacional), derivados do `design-system.html`. Nenhum valor de cor, raio, altura ou espaçamento fora do DS SHALL ser introduzido. Em conflito visual, o `design-system.html` prevalece.

#### Scenario: Paleta clara operacional aplicada
- **WHEN** a tela de Lote é renderizada
- **THEN** o fundo é `--bg #E8ECF4`, superfície `#FFFFFF`, bordas `--border #C5CFDD` / `--border-strong #94A2B8`, faixa de zona `--zone #E6EBF3`
- **AND** a ação usa laranja `--accent #E85D04` com texto `--on-accent #21130A` (nunca branco sobre laranja)

#### Scenario: Espaçamentos na escala oficial
- **WHEN** qualquer espaçamento é aplicado
- **THEN** ele pertence à escala oficial `4 · 8 · 12 · 16 · 24 · 32 · 40 · 48 · 64`
- **AND** tokens off-scale do mockup original foram remapeados ao vizinho válido (`--sp-2`→4, `--sp-6`→8, `--sp-10`→12, `--sp-14`→16, `--sp-20`→24)

#### Scenario: Alturas normalizadas à escala
- **WHEN** botões e campos são renderizados
- **THEN** CTA = 56px, botão padrão = 44px, fantasma compacto = 34px, campo = 40px

#### Scenario: Escala tipográfica consolidada
- **WHEN** texto é renderizado na tela de Lote
- **THEN** eyebrows/uppercase = 11px, textos secundários (hints, chips, metadados, sub-labels, badges) = 12px, corpo/UI = 13px, títulos/CTA = 14–16px, números mono do rodapé = 16px

#### Scenario: Sem sombras laranja
- **WHEN** qualquer elemento de ação é renderizado
- **THEN** não há glow/sombra laranja; só elevação neutra do DS (`--shadow` / `--shadow-2`) em cartão flutuante, modal e painel deslizante

