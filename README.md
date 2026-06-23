# MINIATURA STUDIO

**Skill de Claude que crea miniaturas de YouTube de alto CTR (1280×720) listas para subir.**

Director creativo + diseñador de thumbnails que trabaja contigo de principio a fin: entiende tu video, te propone el concepto que más convierte, lo construye con tu foto (HTML) o con IA (Higgsfield), y te entrega el PNG final más variantes A/B para testear.

---

## Qué hace

- 🎯 Diseña pensando en **CTR**: legibilidad a tamaño uña, contraste brutal, una sola idea, curiosity gap.
- 🧠 Te propone **3 conceptos** por video (curiosidad / emoción / contraste) y construyes el ganador.
- 🖼️ **Modo híbrido** de producción:
  - **Camino A — foto propia:** recorta tu foto y la compone en una plantilla HTML 1280×720.
  - **Camino B — sin foto:** genera el sujeto/fondo con IA y compone el texto nítido en HTML.
- ✍️ Texto de **3-5 palabras** con jerarquía y outline legible sobre cualquier fondo.
- 🔬 Render a **PNG 1280×720 (<2MB)** + **prueba de la uña** + **variantes A/B**.
- 📐 Adaptado a las **convenciones de tu nicho** (gaming, finanzas, tech, fitness, educativo, etc.).

---

## Cómo se usa

Con Claude Code o la app, simplemente di:

> "Quiero una miniatura para mi video sobre [tema]"

El skill se activa solo y te guía por 8 fases:

1. **Brief** del video (título, nicho, emoción)
2. **Concepto** de alto CTR (3 propuestas)
3. **Camino** (tu foto o IA)
4. **Composición** (layout, paleta, foco)
5. **Texto** (3-5 palabras, jerarquía)
6. **Producción y render** (PNG 1280×720)
7. **Validación CTR + A/B**
8. **Entrega** (PNG + variantes + estilo de canal guardado)

Tiempo: ~30 min la primera vez, ~25 min las siguientes.

---

## Instalación

Copia la carpeta `miniatura-studio/` a tu directorio de skills:

```bash
cp -r miniatura-studio ~/.claude/skills/
```

Dependencias para el render:

```bash
pip install playwright pillow
playwright install chromium
```

El camino con IA usa las herramientas de Higgsfield vía MCP (recorte de fondo, generación de imagen). El camino con foto propia no requiere IA.

---

## Estructura

```
miniatura-studio/
├── SKILL.md                          # cerebro del skill: identidad, 8 fases, reglas
├── README.md
├── LICENSE.txt
├── references/
│   ├── 01-psicologia-ctr.md          # qué miniaturas convierten + checklist CTR
│   ├── 02-arquetipos-composicion.md  # layouts, nichos, paletas, expresiones
│   ├── 03-texto-jerarquia.md         # pocas palabras, tipografía legible
│   ├── 04-camino-foto-html.md        # Camino A: foto propia → HTML
│   ├── 05-camino-ia-higgsfield.md    # Camino B: IA → sujeto/fondo → texto HTML
│   ├── 06-template-html.md           # template 1280×720, CSS, capas
│   ├── 07-workflow-operativo.md      # paso a paso de las 8 fases
│   └── 08-configuracion-tools.md     # setup, atajos, troubleshooting
└── assets/
    ├── template_thumbnail.html       # lienzo base 1280×720 (L1)
    └── render_thumbnail.py           # render Playwright → PNG + prueba de uña
```

---

## Principios de CTR que aplica

1. **Curiosity gap** — muestra el qué, esconde el cómo.
2. **Cara con emoción real** — ojos grandes, expresión cruda, no stock.
3. **Contraste brutal** — sujeto separado del fondo, colores que chocan.
4. **Una sola idea** — un foco; si todo grita, nada grita.
5. **Prueba de la uña** — si no se lee al 10% en móvil, no sirve.
6. **Miniatura + título = pareja** — se complementan, no se repiten.
7. **3-5 palabras** — gruesas, con outline, legibles sobre cualquier fondo.

---

## Licencia

Ver [LICENSE.txt](LICENSE.txt). Uso personal, educativo y comercial dentro de tu propia marca.
