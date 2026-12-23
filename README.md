# Amkette XS Flow Plus — WebGL Hardware Studio

An interactive 3D WebGL product showcase and hardware inspection studio built with **Three.js**, featuring real-time orbit controls, GLB model rendering, and custom lighting/camera presets.

## Features

- **Interactive 3D Viewer**: Smooth 3D inspection of the hardware model (`mouse.glb`) powered by `Three.js`, `GLTFLoader`, and `OrbitControls`.
- **Asset & Extraction Pipeline**: Includes Node.js and Python utilities (`server.js`, `fetch_sketchfab.py`, `sf_extractor/`) for processing and converting 3D scene assets into GLTF/GLB format.
- **Lightweight Static Serving**: Runs directly with a local static server or Node.js.

## Tech Stack

- **3D / WebGL**: Three.js, GLTFLoader, OrbitControls, GLB
- **Frontend**: HTML5, CSS3, JavaScript
- **Tooling**: Node.js, Python

## Run the 3D preview

Run `node server.js` and open [the preview](http://127.0.0.1:8000). The preview includes the gesture sandbox.

## Run XS Flow Plus Studio on Windows

The native app adds the system tray, mouse gestures, foreground app profiles, and the XS Flow Plus HID bridge.

```powershell
python -m pip install -r native/requirements.txt
python native/xsflow_studio.py
```

Open the studio from the tray icon. It uses port 57124 when available and selects a free loopback port when another studio already uses that port. In the Gestures tab, set the flick distance from 5 to 100 pixels and optionally enable right-click + vertical scroll for volume. Select **Save gesture settings** to apply these controls to the Windows gesture engine.

To build the portable executable, install PyInstaller and run `python -m PyInstaller native/XSFlowPlusStudio.spec`.
