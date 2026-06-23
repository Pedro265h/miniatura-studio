# KB_04 — CAMINO A: FOTO PROPIA → HTML
## Cuando el usuario tiene foto suya (o del sujeto)

---

## 1. CUÁNDO USAR ESTE CAMINO

- El usuario tiene una foto suya / del sujeto / del producto.
- Quiere salir él mismo en la miniatura (lo ideal para marca personal y canales con rostro).
- Quiere control total y resultado reproducible, sin gastar créditos de IA.

---

## 2. FLUJO DEL CAMINO A

```
Foto del usuario
   → 1. Recibir la foto (widget de subida)
   → 2. Recortar fondo (remove_background) si hace falta
   → 3. Limpiar / mejorar (opcional: upscale)
   → 4. Embeber en base64 dentro del HTML
   → 5. Componer en el template 1280×720 (sujeto + texto + efectos)
   → 6. Render a PNG (Playwright)
```

---

## 3. PASO 1 — RECIBIR LA FOTO

El usuario debe aportar la imagen. Como es un archivo local:
- Pídele que la suba. Si está disponible el widget de Higgsfield (`media_upload_widget`), úsalo para que suba su foto local.
- Si la foto está en una URL pública, usa `media_import_url`.
- Pide la **mejor calidad posible**: bien iluminada, rostro nítido, expresión marcada, idealmente sin fondo complejo.

Consejo de captura para el usuario:
- Cara bien iluminada, sin sombras duras.
- Expresión exagerada acorde a la emoción objetivo (ver KB_02 §4).
- Espacio de sobra alrededor (luego recortamos).

---

## 4. PASO 2 — RECORTAR EL FONDO

Para separar al sujeto del fondo y poder recomponerlo sobre la paleta de la miniatura:
- Usa `remove_background` (Higgsfield) sobre la foto → devuelve el sujeto en PNG transparente.
- Esto permite ponerle un fondo de alto contraste, glow y borde (clave para CTR — ver KB_01 §1.3).
- Si el usuario quiere conservar su fondo original, sáltate este paso, pero oscurécelo/desenfócalo en CSS para que el texto resalte.

---

## 5. PASO 3 — MEJORAR (OPCIONAL)

- Si la foto está de baja resolución y se va a ver grande, `upscale_image` a 2K.
- No abuses: la miniatura final es 1280×720; no necesitas 8K.

---

## 6. PASO 4 — EMBEBER EN BASE64

Para que el HTML sea standalone y el render sea fiel:
- Convierte el PNG del sujeto a base64 e insértalo como `background-image` o `<img src="data:image/png;base64,...">`.
- Igual para cualquier textura/fondo local.
- Evita `src` a URLs remotas en el HTML de render (pueden fallar o tardar).

Snippet de conversión (en el build script):
```python
import base64
def to_data_uri(path, mime="image/png"):
    with open(path, "rb") as f:
        b64 = base64.b64encode(f.read()).decode()
    return f"data:{mime};base64,{b64}"
```

---

## 7. PASO 5 — COMPONER

Usa el template de KB_06. Decisiones de composición (KB_02):
- Coloca al sujeto recortado en su capa, tamaño 45-55% del lienzo, con `filter: drop-shadow()` o un glow para separarlo.
- Fondo: gradiente o color sólido de alto contraste (paleta de KB_02 §5), o foto del usuario oscurecida/desenfocada.
- Texto en capa superior, lado opuesto al sujeto, con outline (KB_03 §5).
- Refuerzos (flecha/círculo/glow) con moderación.

Capas (z-index de atrás hacia adelante):
1. Fondo (gradiente/color/foto desenfocada)
2. Glow/halo detrás del sujeto
3. Sujeto recortado
4. Texto + outline
5. Refuerzos (flechas, badges)

---

## 8. PASO 6 — RENDER

- Render con `assets/render_thumbnail.py` (Playwright headless), viewport exacto 1280×720, `device_scale_factor=1` (la miniatura ya está a tamaño real; no necesitas 2x salvo que diseñes en 2560×1440 y bajes).
- Verifica peso <2MB. Si pesa más, exporta como JPG calidad 90 o reduce.

---

## 9. ERRORES COMUNES DEL CAMINO A

- ❌ Sujeto sin recorte sobre fondo ruidoso → se pierde. Recorta y dale glow.
- ❌ Foto mal iluminada o expresión neutra → no convierte. Pide otra.
- ❌ Sujeto demasiado pequeño → la cara debe ser grande (1/3 a 1/2 del lienzo).
- ❌ Texto sobre la cara/ojos → muévelo al lado opuesto.
- ❌ Olvidar el outline del texto → ilegible sobre la piel/fondo.
