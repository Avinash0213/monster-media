#!/usr/bin/env bash
# Rebuild site/frames/m (1280x720, 20 fps, 220 frames) from site/frames/d (1920x1080, 24 fps, 264 frames).
# Mobile frame k (0-based) is desktop frame round(k * 24 / 20).
set -euo pipefail
cd "$(dirname "$0")/../site/frames"
mkdir -p m
python3 - <<'PY'
from PIL import Image
for k in range(220):
    src = min(263, round(k * 1.2))
    im = Image.open(f"d/{src+1:04d}.webp").convert("RGB").resize((1280, 720), Image.LANCZOS)
    im.save(f"m/{k+1:04d}.webp", "WEBP", quality=72, method=6)
PY
