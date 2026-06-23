# KB_06 — TEMPLATE HTML 1280×720
## Sistema técnico reutilizable para miniaturas

---

## 1. POR QUÉ HTML→PNG

- Control pixel-perfect del texto (nítido, con outline, sin errores de IA).
- Reproducible y editable: cambias 3 variables CSS y todo cambia.
- Standalone: imágenes embebidas en base64, no depende de internet al renderizar.
- Lienzo EXACTO 1280×720 (16:9), el tamaño que pide YouTube.

El archivo base vive en `assets/template_thumbnail.html`. El render lo hace `assets/render_thumbnail.py` (Playwright).

---

## 2. DESIGN TOKENS (cambia esto por miniatura)

```css
:root {
  /* PALETA — alto contraste (ver KB_02 §5) */
  --bg-1:    #0B1020;   /* fondo gradiente oscuro */
  --bg-2:    #141B33;   /* fondo gradiente claro */
  --accent:  #FFD400;   /* color del texto clave / glow */
  --accent2: #FF3B30;   /* segundo acento opcional */
  --text:    #FFFFFF;   /* texto neutro */
  --outline: #000000;   /* contorno del texto */

  /* TIPOGRAFÍA — gruesa (ver KB_03 §4) */
  --f-display: 'Anton', Impact, 'Arial Narrow Bold', sans-serif;

  /* LAYOUT */
  --safe: 60px;         /* zona segura */
}
```

---

## 3. LIENZO Y CAPAS

```css
* { margin: 0; padding: 0; box-sizing: border-box; }

.thumb {
  width: 1280px;
  height: 720px;
  position: relative;
  overflow: hidden;
  background: linear-gradient(135deg, var(--bg-1), var(--bg-2));
  font-family: var(--f-display);
}

/* Capa 1: fondo imagen (IA o foto desenfocada) */
.bg-img {
  position: absolute; inset: 0;
  background-size: cover; background-position: center;
  /* oscurecer donde irá el texto */
}
.bg-img::after {
  content: ''; position: absolute; inset: 0;
  background: linear-gradient(90deg, rgba(0,0,0,.75) 0%, rgba(0,0,0,.1) 60%);
}

/* Capa 2: glow detrás del sujeto */
.glow {
  position: absolute; width: 620px; height: 620px; border-radius: 50%;
  right: -40px; bottom: -120px;
  background: radial-gradient(circle, var(--accent) 0%, transparent 70%);
  opacity: .55; filter: blur(20px);
}

/* Capa 3: sujeto recortado */
.subject {
  position: absolute; right: 0; bottom: 0; height: 100%;
  filter: drop-shadow(0 0 18px rgba(0,0,0,.6));
}

/* Capa 4: texto */
.text-block {
  position: absolute; left: var(--safe); top: 50%;
  transform: translateY(-50%);
  max-width: 60%;
}
.headline {
  font-size: 150px; line-height: .92; text-transform: uppercase;
  color: var(--text);
  -webkit-text-stroke: 8px var(--outline);
  paint-order: stroke fill;            /* dibuja el stroke detrás del relleno */
  text-shadow: 6px 6px 0 var(--outline);
}
.headline .key { color: var(--accent); display: block; }

/* Capa 5: refuerzos (badge, flecha) — con moderación */
.badge {
  position: absolute; left: var(--safe); top: var(--safe);
  background: var(--accent2); color: #fff;
  font-size: 34px; padding: 8px 20px; border-radius: 10px;
  transform: rotate(-4deg);
}
```

---

## 4. ESTRUCTURA HTML BASE (L1 — sujeto der / texto izq)

```html
<div class="thumb">
  <div class="bg-img" style="background-image:url('data:image/jpeg;base64,...')"></div>
  <div class="glow"></div>
  <img class="subject" src="data:image/png;base64,..." alt="">
  <div class="text-block">
    <div class="headline">
      ESTO
      <span class="key">CAMBIA</span>
      TODO
    </div>
  </div>
  <!-- opcional -->
  <div class="badge">2026</div>
</div>
```

Para otros layouts (KB_02 §1): mueve `.subject` y `.text-block`, o divide `.thumb` en dos columnas para el split antes/después.

---

## 5. AJUSTES POR LAYOUT

- **L2 cara centrada:** `.subject` centrado, `.text-block` en banda superior o inferior (full width, centrado).
- **L3 antes/después:** dos `<div>` al 50%, línea divisoria `::before`, un "VS" centrado.
- **L4 objeto:** `.subject` es el objeto recortado; sin cara.
- **L6 número gigante:** `.headline` con la cifra a `font-size: 300px`.

---

## 6. CALIBRACIÓN DE TAMAÑOS

- Headline dominante: 130-180px (ocupa 25-40% del alto).
- Subordinadas: 60-90px.
- Cara/sujeto: alto 80-100% del lienzo (que sea grande).
- Outline del texto: 6-10px.
- Mantén todo dentro del margen `--safe` (60px), salvo el sujeto que puede sangrar por los bordes.

---

## 7. RENDER

Comando:
```bash
python assets/render_thumbnail.py thumb.html out.png
```
El script abre el HTML en Playwright con viewport 1280×720, espera fuentes/imagenes y captura PNG exacto. Luego valida `<2MB`; si excede, reexporta a JPG q90.

---

## 8. PRUEBA DE LA UÑA

Después de renderizar, genera una versión a escala 10-15% (≈190px de ancho) y MÍRALA. Si el texto y el foco no se entienden ahí, vuelve a Fase 4/5. Esta es la prueba que más miniaturas reprueban.
