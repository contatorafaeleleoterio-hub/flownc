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

exe = EXE(
    pyz,
    a.scripts,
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
    a.binaries,
    a.datas,
    strip=False,
    upx=True,
    upx_exclude=[],
    name='FlowNC',
)
