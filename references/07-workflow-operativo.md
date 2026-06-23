# KB_07 — WORKFLOW OPERATIVO
## Manual paso a paso de las 8 fases — de brief a PNG listo

---

## 1. TIEMPO POR FASE

| Fase | Nombre | Primera vez | Siguientes |
|---|---|---|---|
| 0 | Bienvenida | 1 min | — |
| 1 | Brief del video | 3-5 min | 3 min |
| 2 | Concepto de alto CTR | 5 min | 5 min |
| 3 | Elección de camino | 2 min | 2 min |
| 4 | Composición visual | 5 min | 5 min |
| 5 | Texto y jerarquía | 3-5 min | 3 min |
| 6 | Producción y render | 5-10 min | 5 min |
| 7 | Validación CTR + A/B | 3-5 min | 3 min |
| 8 | Entrega | 2 min | 2 min |
| **TOTAL** | | **30-35 min** | **~25 min** |

---

## 2. FASE 1 — BRIEF [✓ VALIDAR]

### Preguntas esenciales
1. Título (o tentativo) del video.
2. Nicho/canal (define convenciones — KB_02 §3).
3. Promesa/gancho del video en 1 frase.
4. Emoción objetivo (curiosidad, shock, deseo, urgencia).
5. ¿Tiene foto del sujeto o se genera con IA?
6. ¿Serie/estilo de canal a mantener?

### Reglas
- ✅ Pregunta en bloques de 2, no las 6 de golpe.
- ✅ Si el título es vago, ayúdalo a afilarlo (impacta el CTR tanto como la imagen).
- ✅ Identifica el nicho para cargar sus convenciones.
- Output: BRIEF validado.

---

## 3. FASE 2 — CONCEPTO [✓ VALIDAR]

Genera 3 conceptos (curiosidad / emoción-cara / contraste-resultado) en tabla:

| # | Foco visual | Texto tentativo | Paleta | Por qué convierte |
|---|---|---|---|---|
| 1 | ... | ... | ... | ... |
| 2 | ... | ... | ... | ... |
| 3 | ... | ... | ... | ... |

El usuario elige uno o pide mezclar. NO avances sin concepto elegido.

---

## 4. FASE 3 — CAMINO [✓ VALIDAR]

- ¿Tiene foto? → Camino A (KB_04).
- ¿Sin foto / necesita sujeto-fondo IA? → Camino B (KB_05).
- Recuerda: texto SIEMPRE en HTML.

---

## 5. FASE 4 — COMPOSICIÓN [✓ VALIDAR]

Decide layout (KB_02 §1), paleta (KB_02 §5), foco emocional, refuerzos. Describe la composición en palabras (o muestra un mock rápido) y valida antes de producir.

---

## 6. FASE 5 — TEXTO [✓ VALIDAR]

Aplica KB_03: 3-5 palabras, una dominante, no repite el título, tipografía heavy + outline. Valida el texto exacto antes de renderizar.

---

## 7. FASE 6 — PRODUCCIÓN

1. Si Camino A: recibir foto → `remove_background` → embeber.
2. Si Camino B: `generate_image` 16:9 → refinar → embeber.
3. Cargar `assets/template_thumbnail.html`, ajustar tokens, inyectar imagen y texto.
4. Render: `python assets/render_thumbnail.py thumb.html out.png --nail`.
5. Revisar peso <2MB.

---

## 8. FASE 7 — VALIDACIÓN + A/B [✓ VALIDAR]

- Pasa el checklist de CTR (KB_01 §5).
- Mira la prueba de la uña (`out_nail.png`). ¿Se lee? Si no, vuelve a Fase 4/5.
- Genera 2 variantes (cambia foco, texto o color) para A/B.
- Muestra montage lado a lado a escala reducida.

---

## 9. FASE 8 — ENTREGA

- PNG principal 1280×720 (<2MB) + 1-2 variantes A/B.
- Título alineado a la miniatura.
- Checklist marcado.
- Guarda el ESTILO DE CANAL para reusar (bloque del SKILL.md Fase 8).

---

## 10. ERRORES COMUNES (todo el flujo)

- Saltarse la validación del concepto/texto → se produce algo que no convierte.
- No mirar la prueba de la uña → texto ilegible en móvil.
- Repetir el título en la miniatura → desperdicia el espacio.
- Meter demasiado → mata el foco.
- Olvidar las 2 variantes A/B → no hay con qué optimizar.
- PNG >2MB → YouTube lo rechaza.

---

## 11. CHECKLIST FINAL DE ENTREGA

- [ ] PNG 1280×720, 16:9, <2MB.
- [ ] Concepto y texto validados por el usuario.
- [ ] Prueba de la uña aprobada.
- [ ] 2 variantes A/B entregadas.
- [ ] Título alineado a la miniatura.
- [ ] Estilo de canal guardado para reusar.
