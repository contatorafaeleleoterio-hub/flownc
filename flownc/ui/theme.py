"""Tokens de design do FlowNC.

Paleta clara operacional WSD v2.0 (portada do mockup refinado
``docs/operacional/refino-painel/mockup-refinado.html`` / design system):
laranja #E85D04 = ação (texto escuro ``--on-accent #21130A`` sobre laranja),
fundo operacional cinza-azulado #E8ECF4, cartões brancos, foco em anel azul.
Os nomes das constantes são mantidos (o ``style.qss`` referencia por nome);
só os valores migraram. O shell escuro (topo/rail) é trocado para claro na
Seção 2 do port.

Constantes Python para uso no QSS (via ``render_qss``) e em código de UI.
Importável sem instanciar QApplication.
"""
from __future__ import annotations

import string

# ---------------------------------------------------------------------------
# Espaçamentos (px)
# ---------------------------------------------------------------------------
SP_2 = 2
SP_4 = 4
SP_8 = 8
SP_12 = 12
SP_16 = 16
SP_24 = 24
SP_32 = 32
SP_40 = 40
SP_48 = 48
SP_64 = 64

# ---------------------------------------------------------------------------
# Fontes (family stacks — para uso em QSS font-family)
# ---------------------------------------------------------------------------
FONT_SANS = '"IBM Plex Sans", system-ui, "Segoe UI", Roboto, sans-serif'
FONT_MONO = '"IBM Plex Mono", "Consolas", ui-monospace, monospace'

# Família curta (para QFont)
FONT_SANS_FAMILY = "IBM Plex Sans"
FONT_MONO_FAMILY = "IBM Plex Mono"
FONT_SANS_FALLBACK = "Segoe UI"
FONT_MONO_FALLBACK = "Consolas"

# ---------------------------------------------------------------------------
# Tipografia — (peso, tamanho px, line-height)
# ---------------------------------------------------------------------------
T_LABEL_WEIGHT = 700
T_LABEL_SIZE = 11  # eyebrow/uppercase (escala consolidada WSD v2.0: 11)
T_LABEL_LH = 1.4

T_CAPTION_WEIGHT = 600
T_CAPTION_SIZE = 12
T_CAPTION_LH = 1.4

T_UI_WEIGHT = 600
T_UI_SIZE = 13
T_UI_LH = 1.0

T_BODY_WEIGHT = 400
T_BODY_SIZE = 14
T_BODY_LH = 1.5

T_BODY_STRONG_WEIGHT = 600
T_BODY_STRONG_SIZE = 14
T_BODY_STRONG_LH = 1.5

T_HEADING_WEIGHT = 700
T_HEADING_SIZE = 15
T_HEADING_LH = 1.2

T_DISPLAY_WEIGHT = 600
T_DISPLAY_SIZE = 16
T_DISPLAY_LH = 1.0

T_MONO_SM_WEIGHT = 600
T_MONO_SM_SIZE = 12
T_MONO_SM_LH = 1.4

T_MONO_MD_WEIGHT = 600
T_MONO_MD_SIZE = 14
T_MONO_MD_LH = 1.0

T_MONO_LG_WEIGHT = 600
T_MONO_LG_SIZE = 16
T_MONO_LG_LH = 1.0

T_MONO_DISPLAY_WEIGHT = 700
T_MONO_DISPLAY_SIZE = 24
T_MONO_DISPLAY_LH = 1.0

# Editor (corpo mono)
ED_FONT_SIZE = 13
ED_LINE_HEIGHT = 21

# ---------------------------------------------------------------------------
# Cores — paleta v4 (:root de painel-final.v4.html)
# ---------------------------------------------------------------------------

# Fundos — paleta clara operacional (nomes mantidos; valores do mockup refinado)
COLOR_BG_BASE = "#E8ECF4"          # --bg (fundo operacional do app)
COLOR_BG_SUBTLE = "#EDF1F8"        # --surface-2
COLOR_BG_RAIL = "#DCE3EF"          # --rail (faixa clara; shell claro entra na Seção 2)
COLOR_BG_SURFACE = "#E8ECF4"       # fundo da janela / QStackedWidget (--bg)
COLOR_WHITE = "#FFFFFF"            # --surface (cartões)
COLOR_PANEL_LEFT = "#E7ECF3"       # --sec-tint (hover claro)
COLOR_PANEL_RIGHT = "#DCE3EF"      # tint pressionado
COLOR_ZONE = "#E6EBF3"             # --zone (cabeçalhos/toolbars/rodapé de zona)
COLOR_SURFACE_2 = "#EDF1F8"        # --surface-2
COLOR_SEC_TINT = "#E7ECF3"         # --sec-tint

# Textos
COLOR_TEXT_PRIMARY = "#18212E"     # --tx-1
COLOR_TEXT_SECONDARY = "#4A5A70"   # --tx-2
COLOR_TEXT_TERTIARY = "#536179"    # --tx-3 (escurecido = contraste de estado elevado)

# Bordas
COLOR_BORDER = "#C5CFDD"           # --border
COLOR_BORDER_STRONG = "#94A2B8"    # --border-strong

# Interativo (azul-ardósia)
COLOR_INTERACTIVE = "#2B3A4A"
COLOR_INTERACTIVE_HV = "#1F2C39"
COLOR_INTERACTIVE_BG = "#E5EAF2"
COLOR_SLATE_2 = "#3A4F63"

# Botão "ghost" (ações leves do cabeçalho de seção)
COLOR_GHOST_HOVER = "#CDD5E2"

# Semânticas (DS — tríades do mockup refinado)
COLOR_SUCCESS = "#1A7A3C"          # --ok
COLOR_SUCCESS_BG = "#E7F5EC"       # --ok-bg
COLOR_SUCCESS_BORDER = "#9AD3AD"   # --ok-bd
COLOR_WARNING = "#97670A"          # --warn (atenção/conflito âmbar)
COLOR_WARNING_BG = "#FBF1DC"       # --warn-bg
COLOR_WARNING_BORDER = "#E4C273"   # --warn-bd
COLOR_DANGER = "#C0271E"           # --err (erro bloqueante)
COLOR_DANGER_BG = "#FCEBE9"        # --err-bg
COLOR_DANGER_BORDER = "#F0A49C"    # --err-bd
COLOR_ON_ERR = "#FFFFFF"           # --on-err
# Info (DS — azul informativo)
COLOR_INFO = "#1D5BD6"             # --info
COLOR_INFO_BG = "#E9F0FE"          # --info-bg
COLOR_INFO_BORDER = "#A9C6F7"      # --info-bd

# CTA / Acento laranja (ação principal — texto escuro sobre laranja)
COLOR_CTA = "#E85D04"
COLOR_CTA_START = "#E85D04"
COLOR_CTA_END = "#E85D04"
COLOR_CTA_TEXT = "#21130A"         # --on-accent (branco sobre laranja descartado)
COLOR_CTA_TEXT_SOFT = "#5A3A1E"    # subtítulo escuro sobre laranja
COLOR_ACCENT = "#E85D04"           # --accent
COLOR_ACCENT_HV = "#CF5204"        # --accent-hv
COLOR_ACCENT_ACTIVE = "#A8430A"    # --accent-ac
COLOR_ACCENT_BG = "#FFF1E8"        # --accent-bg
COLOR_ACCENT_BORDER = "#F4B48C"    # --accent-bd
COLOR_ON_ACCENT = "#21130A"        # --on-accent (texto/ícone sobre laranja)
COLOR_ON_ACCENT_SOFT = "rgba(33,19,10,.22)"  # contorno interno do CTA terminal
COLOR_ON_SEC = "#FFFFFF"           # --on-sec (texto sobre slate)

# Desabilitado (--sec-tint / --tx-3)
COLOR_BTN_DISABLED_BG = "#E7ECF3"
COLOR_BTN_DISABLED_TEXT = "#536179"
COLOR_DISABLED_BG = "#E7ECF3"

# Utilitários
COLOR_OVERLAY = "rgba(15,21,33,.50)"   # --scrim
COLOR_CODE_BG = "#EEF1F7"              # --code-bg
COLOR_MODAL_FOOTER = "#E5EAF2"
COLOR_SPINNER_TRACK = "#DDE3EE"

# Topo + Rail (azul-ardósia escuro — color-head do v4; topo e rail compartilham)
COLOR_HEAD = "#2B3A4A"
COLOR_HEAD_BORDER = "#1F2C39"
COLOR_RAIL = "#2B3A4A"
COLOR_TOP = "#2B3A4A"
COLOR_RAIL_TEXT = "#B9C6D6"
COLOR_RAIL_FOOT = "#5E748B"
# Azul da marca FlowNC (símbolo "flow" no topo do rail) — lê bem no fundo escuro.
COLOR_BRAND = "#3b82f6"
# Azul do wordmark da marca, usado como AÇÃO em painel claro (exceção pontual à
# Regra de Ouro: só o botão "+ Adicionar programa" leva o azul da marca; o resto
# do painel mantém laranja=ação principal / slate=ação secundária). Ver DECISOES.
COLOR_BRAND_ACTION = "#2563EB"
COLOR_BRAND_ACTION_HV = "#1D4FD7"
COLOR_TOP_BORDER_SOFT = "#4A6076"
COLOR_TOP_BTN_TEXT = "#D7E0EA"

# Editor
COLOR_EDITOR_GUTTER = "#EEF1F4"
COLOR_EDITOR_GUTTER_TEXT = "#9aa3ad"
COLOR_OCCURRENCE = "#FAEED5"
COLOR_OCCURRENCE_CURRENT = "#FBD46A"

# ---------------------------------------------------------------------------
# Raios de borda (px) — v4
# ---------------------------------------------------------------------------
RADIUS_XS = 2
RADIUS_SM = 4
RADIUS_MD = 8
RADIUS_LG = 14
RADIUS_PILL = 999

# ---------------------------------------------------------------------------
# Alturas de controle (px)
# ---------------------------------------------------------------------------
H_CTA = 56
H_BTN = 44
H_GHOST = 34
H_FIELD = 40

# ---------------------------------------------------------------------------
# Dimensões de layout (px) — v4
# ---------------------------------------------------------------------------
DIM_TOP = 54           # --h-top (topbar WSD v2.0)
DIM_BOTTOM = 72        # --h-bottom (rodapé de resumo)
DIM_RAIL = 84          # legado (rail v4 vertical) — mantido p/ compat
SBNAV_W = 232          # menu lateral expandido (sbnav)
SBNAV_W_COL = 60       # menu lateral recolhido
DIM_CONTENT_MAX = 1240  # largura máx. do conteúdo central
DIM_GUTTER = 48
DIM_STRIP = 216
APP_MIN = 1180
APP_MAX = 1800
BORDER_WIDTH = 1

# ---------------------------------------------------------------------------
# Sombras e efeitos (valores CSS — usados em QSS quando suportado)
# ---------------------------------------------------------------------------
FOCUS_RING = "0 0 0 3px rgba(46,107,230,.45)"   # --ring (anel azul de foco)
METAL = (
    "inset 0 1px 0 rgba(255,255,255,.35),"
    " 0 1px 2px rgba(20,28,38,.08)"
)
SHADOW = "0 5px 16px rgba(20,28,38,.13)"        # --shadow (cartão flutuante)
SHADOW_2 = "0 16px 40px rgba(20,28,40,.18)"     # --shadow-2 (modal/menu)
SHADOW_SCREEN = "0 12px 32px rgba(0,0,0,.22)"
SHADOW_MODAL = "0 16px 40px rgba(0,0,0,.30)"


# ---------------------------------------------------------------------------
# Interpolação de tokens no QSS
# ---------------------------------------------------------------------------
def _token_map() -> dict[str, str]:
    """Mapa nome→valor de todos os tokens deste módulo (placeholders QSS).

    Inclui tokens de texto (cores, fontes) **e** numéricos (espaçamentos, raios,
    alturas), estes convertidos para string — assim ``${RADIUS_SM}`` vira ``"4"``.
    Sem isso, usar um token numérico no QSS lançaria ``KeyError`` e descartaria
    todo o estilo, caindo no tema nativo do Qt (fundo escuro no Windows).
    """
    return {
        k: str(v)
        for k, v in globals().items()
        if k.isupper() and isinstance(v, (str, int, float))
    }


def render_qss(template: str) -> str:
    """Interpola ``${TOKEN}`` no template QSS com os tokens deste módulo.

    Levanta ``KeyError`` se o template referenciar um token inexistente — o que
    mantém o contrato "todos os valores de cor vêm de tokens de theme.py".
    """
    return string.Template(template).substitute(_token_map())
