# KB_05 — CAMINO B: SIN FOTO → IA (HIGGSFIELD)
## Cuando no hay foto, o se necesita sujeto/fondo generado

---

## 1. CUÁNDO USAR ESTE CAMINO

- El usuario NO tiene foto utilizable.
- El concepto necesita un sujeto/escena imposible de fotografiar (algo gigante, surrealista, un objeto que no tiene).
- Quiere un fondo o escena cinematográfica generada.
- Un canal sin rostro (faceless): objetos, escenas, conceptos.

> Regla de oro del camino B: **la IA genera el sujeto/fondo, el TEXTO se compone en HTML.** Nunca pidas a la IA que escriba el texto de la miniatura: sale borroso, deformado o con errores ortográficos.

---

## 2. FLUJO DEL CAMINO B

```
Concepto de miniatura
   → 1. (recomendar modelo) models_explore(action:'recommend')
   → 2. Generar sujeto o escena (generate_image) a 16:9
   → 3. (opcional) remove_background si quieres recomponer el sujeto
   → 4. (opcional) upscale_image / outpaint_image para encuadre
   → 5. Embeber el asset en el HTML (base64 vía data URI)
   → 6. Componer texto + efectos en HTML
   → 7. Render a PNG 1280×720
```

---

## 3. PASO 1 — ELEGIR MODELO

Si no estás seguro de qué modelo usar, llama `models_explore(action:'recommend')` con el objetivo (p.ej. "thumbnail 16:9, sujeto realista con emoción, alto contraste"). Luego usa `generate_image`.

---

## 4. PASO 2 — GENERAR LA IMAGEN

Usa `generate_image`. Claves del prompt para miniaturas:
- **Aspect ratio 16:9** (lienzo de miniatura).
- Pide **alto contraste, iluminación dramática, sujeto nítido, fondo simple o desenfocado**.
- Pide la **emoción** explícita si es un rostro ("expresión de shock, ojos muy abiertos, boca abierta").
- Pide **espacio negativo a un lado** para colocar el texto después ("composición con espacio vacío a la izquierda para texto").
- NO pidas texto/letras en la imagen.

Plantilla de prompt:
```
Thumbnail de YouTube, 16:9, [SUJETO] con [EMOCIÓN], iluminación dramática de alto
contraste, colores saturados [PALETA], fondo simple desenfocado, sujeto nítido en
primer plano, espacio negativo a la [izquierda/derecha] para texto, estilo
cinematográfico, sin texto ni letras.
```

Genera 2-3 variantes y elige la de mejor composición y emoción.

---

## 5. PASO 3-4 — REFINAR (OPCIONAL)

- `remove_background`: si quieres aislar el sujeto generado y ponerlo sobre tu propia paleta/glow.
- `upscale_image`: si la salida es de baja resolución para 1280×720.
- `outpaint_image`: si necesitas extender el encuadre para que quede 16:9 perfecto o ganar espacio para texto.
- `reframe`: para reencuadrar a 16:9 si vino en otra proporción.

---

## 6. PASO 5-6 — COMPONER EL TEXTO EN HTML

Aquí está la diferencia clave con generar "todo con IA":
- Mete la imagen IA como **fondo** del template 1280×720 (data URI base64).
- Sobre ella, en capa HTML, va el **texto nítido** con outline (KB_03) y los refuerzos.
- Oscurece/degrada la imagen donde va el texto (gradiente CSS) para legibilidad.
- Resultado: imagen IA potente + texto perfecto y nítido. Lo mejor de ambos mundos.

---

## 7. PASO 7 — RENDER

Igual que el camino A: `assets/render_thumbnail.py`, 1280×720, peso <2MB.

---

## 8. MANEJO DE MEDIA EN HIGGSFIELD (recordatorio)

- Archivo LOCAL del usuario → `media_upload_widget` (no se puede leer un adjunto del chat).
- Imagen desde URL pública → `media_import_url`, y usa el `media_id` devuelto (no pegues la URL cruda en `medias[].value`).
- Para generación pura desde texto, no necesitas subir nada.
- Revisa créditos con `balance` si vas a generar varias variantes.

---

## 9. ERRORES COMUNES DEL CAMINO B

- ❌ Pedir a la IA que ponga el texto → siempre sale mal. Texto en HTML.
- ❌ Generar en proporción cuadrada y recortar → pierdes encuadre. Pide 16:9.
- ❌ Imagen muy cargada sin espacio para texto → pide espacio negativo.
- ❌ Caras IA con expresión rara/uncanny → genera variantes y elige; o usa el camino A.
- ❌ Olvidar oscurecer la zona del texto → ilegible.
- ❌ Quemar créditos generando 10 variantes → genera 2-3 y refina la mejor.
