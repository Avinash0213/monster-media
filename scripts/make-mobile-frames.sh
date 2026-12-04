#!/usr/bin/env bash
# Builds the phone/tablet frame sets from the desktop frames (frames/d, 264 @ 24fps):
#   frames/m: 1280x720, 220 @ 20fps (tablets, 600-899px wide)
#   frames/s:  960x540, 220 @ 20fps (phones, under 600px wide)
set -euo pipefail
cd "$(dirname "$0")/../site/frames"
mkdir -p m s
python3 - <<'PY'
from PIL import Image
for k in range(220):
    src = min(263, round(k * 1.2))
    im = Image.open(f"d/{src+1:04d}.webp").convert("RGB")
    im.resize((1280, 720), Image.LANCZOS).save(f"m/{k+1:04d}.webp", "WEBP", quality=72, method=6)
    im.resize((960, 540), Image.LANCZOS).save(f"s/{k+1:04d}.webp", "WEBP", quality=70, method=6)
PY
