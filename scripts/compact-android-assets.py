"""Compact only the generated Android frontend, keeping the source art intact."""
import base64
from pathlib import Path

from PIL import Image

root = Path(__file__).resolve().parents[1]
dist = root / "dist"

# Tesseract's single-file worker core embeds the same binary. Keep a
# standalone file if a future upgrade switches to a separate WASM fetch.
wasm = dist / "ocr/core/tesseract-core-simd-lstm.wasm"
if wasm.exists() and base64.b64encode(wasm.read_bytes()) in wasm.with_suffix(".wasm.js").read_bytes():
    wasm.unlink()

# The CSS uses a 3x3 percentage grid. Retain 144px per frame on phones.
for source in (root / "public/mascots").glob("*.webp"):
    with Image.open(source) as sheet:
        if sheet.size == (1080, 1080):
            sheet.resize((432, 432), Image.Resampling.LANCZOS).save(
                dist / "mascots" / source.name, quality=80, method=4
            )
