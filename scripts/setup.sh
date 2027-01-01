#!/usr/bin/env bash
# One-time setup: three.js, GSAP, the free narrator voice and numpy. Everything stays inside this folder.
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
for c in node npm python3 ffmpeg ffprobe; do command -v "$c" >/dev/null || { echo "Missing: $c. Install it and run this again."; exit 1; }; done
[ "$(node -p 'process.versions.node.split(".")[0]')" -ge 22 ] || { echo "Node 22 or newer is needed (found $(node -v))."; exit 1; }
cd "$ROOT/engine" && npm install --no-audit --no-fund --loglevel=error
mkdir -p vendor && cp node_modules/gsap/dist/gsap.min.js vendor/gsap.min.js
[ -x "$ROOT/.venv/bin/python" ] || python3 -m venv "$ROOT/.venv"
"$ROOT/.venv/bin/python" -m pip install --quiet "numpy>=1.24,<3"
echo "Ready. The narrator model (about 90 MB) downloads the first time you build."
