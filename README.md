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

## Getting Started

Serve the project locally using Node.js or any static HTTP server:

```bash
node server.js
```

Or with Python:

```bash
python -m http.server 8000
```

Then open `http://localhost:8000` in your browser.
