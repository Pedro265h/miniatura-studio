# KB_08 — CONFIGURACIÓN Y HERRAMIENTAS
## Setup, atajos y troubleshooting

---

## 1. HERRAMIENTAS QUE USA EL SKILL

| Herramienta | Para qué | Camino |
|---|---|---|
| **Playwright** (Python) | Render HTML → PNG 1280×720 | A y B |
| **Pillow** (Python) | Normalizar tamaño, peso, prueba de uña | A y B |
| **Higgsfield · remove_background** | Recortar fondo del sujeto | A (y B opcional) |
| **Higgsfield · generate_image** | Generar sujeto/fondo 16:9 | B |
| **Higgsfield · upscale_image / outpaint / reframe** | Refinar el asset IA | B |
| **Higgsfield · media_upload_widget / media_import_url** | Subir foto local / importar de URL | A |
| **Higgsfield · models_explore** | Recomendar modelo de generación | B |

---

## 2. SETUP INICIAL

```bash
pip install playwright pillow
playwright install chromium
```

Las herramientas de Higgsfield están disponibles vía MCP (no requieren install local). Revisa créditos con `balance` antes de generar varias variantes.

---

## 3. FUENTES

- Para producción real, **embebe la fuente** en base64 dentro del HTML (render offline y fiel), igual que hace carrusel-studio en `assets/kits_tipograficos/*/fonts_embedded.css`.
- El template de ejemplo usa Anton vía Google Fonts CDN por simplicidad; si renderizas sin internet, reemplázalo por `@font-face` con la fuente en base64.
- Familias heavy recomendadas (OFL, gratis): Anton, Archivo Black, Bebas Neue, Oswald, Montserrat (Black), Inter (Black).

Para generar un CSS de fuentes embebidas puedes adaptar el `generate_kit_fonts.py` de carrusel-studio.

---

## 4. ATAJOS DEL USUARIO

- `@reusar` → salta el descubrimiento de estilo; aplica el estilo de canal guardado y va directo al brief del video.
- `@ia` → fuerza camino B (genera con IA aunque haya foto).
- `@foto` → fuerza camino A.
- `@rapido` → versión exprés: 1 concepto + render, sin las 3 propuestas (para usuarios con prisa que ya saben qué quieren).
- `@serie` → fija plantilla base de canal; en siguientes videos solo cambia foco/texto.

---

## 5. SALIDA / DÓNDE GUARDAR

- Entrega el PNG en el chat y/o guárdalo donde el usuario indique.
- Nombre sugerido: `miniatura-[tema]-[fecha].png` y variantes `-A`, `-B`.
- Si el usuario las quiere en su nube/Drive, pregúntale la carpeta.

---

## 6. TROUBLESHOOTING

| Problema | Causa probable | Solución |
|---|---|---|
| Texto borroso | Se generó con IA | Componer texto en HTML (KB_05 §6) |
| Texto ilegible sobre fondo | Sin outline/banda | Añadir `-webkit-text-stroke` grueso o banda (KB_03 §5) |
| Sujeto se pierde en el fondo | Sin recorte/separación | `remove_background` + glow/borde |
| PNG >2MB | Imagen pesada | Script reexporta a JPG q90 automáticamente |
| Render sale en blanco | Fuente/imagen no cargó | Aumentar wait, embeber fuente, usar data URI |
| Tamaño ≠ 1280×720 | Escalado del navegador | El script normaliza con Pillow; usa `device_scale_factor=1` |
| Cara IA "uncanny" | Modelo/prompt | Generar variantes y elegir, o usar camino A |
| No se lee en móvil | Diseñado solo a tamaño grande | Mirar `*_nail.png` y rediseñar foco/texto |

---

## 7. LÍMITES TÉCNICOS DE YOUTUBE (recordatorio)

- Resolución recomendada: **1280×720** (mínimo 640px de ancho).
- Relación de aspecto: **16:9**.
- Formatos: JPG, PNG, GIF (usa PNG o JPG).
- Peso máximo: **2 MB**.
