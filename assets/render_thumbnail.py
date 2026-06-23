#!/usr/bin/env python3
"""
render_thumbnail.py — Renderiza un HTML de miniatura a PNG 1280x720 con Playwright.

Garantiza el lienzo EXACTO de YouTube (1280x720, 16:9) sin escalado, espera a que
carguen fuentes e imágenes, captura el nodo .thumb (o el viewport completo), y
verifica el límite de peso de YouTube (<2MB). Si excede, reexporta a JPG q90.

Además puede generar una "prueba de la uña" (versión reducida ~190px de ancho)
para validar la legibilidad en móvil.

USO:
    python render_thumbnail.py entrada.html salida.png
    python render_thumbnail.py entrada.html salida.png --nail        # + prueba de uña
    python render_thumbnail.py entrada.html salida.png --scale 2      # diseñar en 2x y bajar

REQUISITOS:
    pip install playwright pillow
    playwright install chromium
"""

import sys
import argparse
from pathlib import Path

W, H = 1280, 720
MAX_BYTES = 2 * 1024 * 1024  # 2MB, límite de YouTube


def render(html_path: str, out_path: str, scale: int = 1, nail: bool = False):
    from playwright.sync_api import sync_playwright

    html_path = Path(html_path).resolve()
    out_path = Path(out_path).resolve()
    if not html_path.exists():
        sys.exit(f"No existe el HTML: {html_path}")

    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(
            viewport={"width": W, "height": H},
            device_scale_factor=scale,
        )
        page.goto(html_path.as_uri())
        # Esperar fuentes web e imágenes
        page.wait_for_timeout(400)
        try:
            page.evaluate("document.fonts && document.fonts.ready")
        except Exception:
            pass
        page.wait_for_load_state("networkidle")

        node = page.query_selector("#thumb") or page.query_selector(".thumb")
        if node:
            node.screenshot(path=str(out_path))
        else:
            page.screenshot(path=str(out_path), clip={"x": 0, "y": 0, "width": W, "height": H})
        browser.close()

    _normalize_and_check(out_path)
    if nail:
        _nail_test(out_path)


def _normalize_and_check(out_path: Path):
    """Asegura 1280x720 exacto y peso <2MB."""
    from PIL import Image

    img = Image.open(out_path).convert("RGB")
    if img.size != (W, H):
        img = img.resize((W, H), Image.LANCZOS)
        img.save(out_path)

    size = out_path.stat().st_size
    if size > MAX_BYTES:
        jpg = out_path.with_suffix(".jpg")
        img.save(jpg, "JPEG", quality=90, optimize=True)
        print(f"PNG pesaba {size/1e6:.2f}MB (>2MB). Exportado JPG q90: {jpg} "
              f"({jpg.stat().st_size/1e6:.2f}MB)")
    else:
        print(f"OK {out_path.name}  {W}x{H}  {size/1e6:.2f}MB")


def _nail_test(out_path: Path):
    """Genera una versión reducida (~190px ancho) para la prueba de la uña."""
    from PIL import Image

    img = Image.open(out_path)
    nail_w = 190
    nail_h = round(nail_w * H / W)
    thumb = img.resize((nail_w, nail_h), Image.LANCZOS)
    nail_path = out_path.with_name(out_path.stem + "_nail.png")
    thumb.save(nail_path)
    print(f"Prueba de uña: {nail_path}  ({nail_w}x{nail_h}) — míralo: ¿se lee el texto?")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("html")
    ap.add_argument("out")
    ap.add_argument("--scale", type=int, default=1, help="device_scale_factor (1 o 2)")
    ap.add_argument("--nail", action="store_true", help="generar prueba de la uña")
    args = ap.parse_args()
    render(args.html, args.out, scale=args.scale, nail=args.nail)


if __name__ == "__main__":
    main()
