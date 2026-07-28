# -*- mode: python ; coding: utf-8 -*-

a = Analysis(
    ['main.py'],
    pathex=[],
    binaries=[],
    datas=[
        ('ui/style.qss', 'ui'),
        ('assets/fonts', 'assets/fonts'),
        ('assets/logo', 'assets/logo'),
        ('assets/js', 'assets/js'),
        ('data_default', 'data_default'),
        # UI real (HTML) carregada pelo web_shell + recursos que o HTML referencia
        # por caminho relativo: fontes em ../../flownc/assets/fonts e logo em ../logo.
        ('../docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html', 'docs/_canonico'),
        # Manual Fanuc — fonte da Biblioteca de Consulta read-only (bridge getFanucManual)
        ('../docs/PLANEJAMENTO/manuais/Manual_Programacao_Fanuc_CNC.md', 'docs/PLANEJAMENTO/manuais'),
        ('assets/fonts', 'flownc/assets/fonts'),
        ('assets/js', 'flownc/assets/js'),
        ('../docs/logo', 'docs/logo'),
    ],
    hiddenimports=[],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    noarchive=False,
    optimize=0,
)
pyz = PYZ(a.pure)

# Splash do bootloader: aparece IMEDIATAMENTE ao clicar no EXE (antes do
# Python carregar), evitando cliques repetidos durante a abertura lenta.
# Imagem gerada por tools/gera_splash.py; fechado em main.py (_fechar_splash).
splash = Splash(
    'assets/logo/splash.png',
    binaries=a.binaries,
    datas=a.datas,
)

exe = EXE(
    pyz,
    a.scripts,
    splash,
    [],
    exclude_binaries=True,
    name='FlowNC',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    console=False,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
    icon='assets/logo/flownc.ico',
)
coll = COLLECT(
    exe,
    splash.binaries,
    a.binaries,
    a.datas,
    strip=False,
    upx=True,
    upx_exclude=[],
    name='FlowNC',
)
