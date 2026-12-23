# -*- mode: python ; coding: utf-8 -*-


from pathlib import Path

provided_directory = Path(SPECPATH).resolve()
native_directory = provided_directory if provided_directory.name == "native" else (
    provided_directory.parent / "web_overclock_studio" / "native"
)
web_directory = native_directory.parent
web_assets = ("index.html", "mouse.glb", "three.min.js", "GLTFLoader.js", "OrbitControls.js", "images")

a = Analysis(
    [str(native_directory / "xsflow_studio.py")],
    pathex=[],
    binaries=[],
    datas=[(str(web_directory / asset), "web_overclock_studio") for asset in web_assets],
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
    a.binaries,
    a.datas,
    [],
    name='XSFlowPlusStudio',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=False,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=False,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
    icon=[str(native_directory / "xsflow.ico")],
)
