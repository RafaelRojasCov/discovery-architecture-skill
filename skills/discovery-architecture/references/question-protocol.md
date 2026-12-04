# Protocolo de preguntas al aprobador

Objetivo: que el aprobador (el rol configurado; por defecto el Product Owner,
«PO») decida rápido y bien. Cada pregunta trae el trabajo hecho: la opción
recomendada investigada, alternativas reales y consecuencias.

Esta política prevalece sobre la de cualquier otro skill mientras
`discovery-architecture` orquesta (incluido `egm-draft`, que prohíbe
recomendar).

## 1. Qué merece una pregunta

Pregunta solo lo que cumple al menos una condición:

- Es difícil o caro de revertir (modelo de datos y aislamiento, identidad y
  acceso, persistencia, contratos externos, integraciones, dinero, retención de
  datos).
- Cambia el alcance, el negocio o la experiencia del usuario.
- Tiene implicancias legales, de privacidad, de seguridad o de costo.
- La especificación es ambigua o se contradice.
- Hay al menos dos alternativas defendibles con trade-offs reales.

Lo mecánico (nombres de archivo, formato, convenciones con una única respuesta
razonable) lo decides tú y lo registras como `PROPUESTA` si tiene impacto, o no
lo registras.

## 2. Investigación previa (obligatoria)

Para cada decisión del lote, lanza un `arch-decision-researcher` (o investiga tú
si el entorno no tiene subagentes, ver `harnesses.md` §4) con:

```
Decisión: DEC-NNN — <pregunta concreta>
Contexto del producto: <2–4 líneas: qué es, usuarios, escala, fase, regulación si aplica>
Restricciones: <DEC aprobadas relacionadas, NFR, stack aprobado, presupuesto, equipo>
Archivos a leer: <rutas absolutas: DECISION_REGISTER, NFR, módulo afectado…>
Bloquea: <código configurado>
Idioma de la respuesta: <idioma de los documentos>
```

Lánzalos en paralelo (un mensaje, varias llamadas). Mientras trabajan no
repitas su búsqueda.

Evalúa lo que devuelven antes de usarlo:

- ¿La recomendación contradice una DEC aprobada? Entonces se descarta o se
  presenta explícitamente como cambio de esa DEC.
- ¿Las fuentes son primarias y vigentes (documentación oficial, norma,
  estándar)? Si la confianza es baja, dilo en la pregunta.
- ¿Las alternativas son reales o relleno? Elimina las de relleno.

## 3. Registrar antes de preguntar

Escribe cada decisión en `DECISION_REGISTER.md` como `PROPUESTA`, con la
recomendación completa en la columna «Recomendación». El chat no es memoria: si
la sesión se corta, el registro conserva el estado.

## 4. Formato de la pregunta

Usa la herramienta de preguntas del entorno (`AskUserQuestion` en Claude Code,
`ask_question` en Antigravity, `ask_user` en Gemini CLI; ver `harnesses.md`):

- Hasta **4 preguntas por llamada** si la herramienta lo permite; agrupa
  decisiones del mismo tema.
- Una decisión por pregunta. El texto empieza con el ID:
  `DEC-NNN · ¿<pregunta concreta>?`. Debe entenderse sola (el aprobador puede
  no ver el resto del chat mientras responde).
- `header`: tema corto (≤12 caracteres): `Datos`, `Auth`, `Despliegue`.
- Opciones (2–4):
  - **Primera:** la recomendada, con etiqueta terminada en `(Recomendada)`. En
    la descripción: el porqué en una frase y el costo principal asumido.
  - **Resto:** alternativas reales, cada una con su ventaja y su costo.
  - No añadas "Otra": la herramienta ya la ofrece. El aprobador la usa para
    aprobar con cambios o proponer otra cosa.
- Si la decisión es numérica (plazos, cuotas, límites), la recomendada lleva el
  valor y su fundamento (`<valor>: <práctica o estándar>, alineado con NFR-…`).
- Usa `multiSelect: true` solo cuando las opciones no son excluyentes (por
  ejemplo, qué integraciones entran en el primer hito).
- Si hace falta contexto largo (comparativas, costos), escríbelo en el
  documento correspondiente o en el ADR `PROPOSED` y cita la ruta en la
  pregunta, en vez de meterlo en las opciones.

Antes de la llamada, escribe en el chat 2–4 líneas: qué lote se decide, por qué
ahora (qué bloquea) y dónde está el detalle.

Ejemplo (dominio genérico):

```json
{
  "question": "DEC-012 · ¿Cómo se despliega el backend en el primer hito?",
  "header": "Despliegue",
  "multiSelect": false,
  "options": [
    {"label": "Contenedores serverless (Recomendada)",
     "description": "Escala a cero y casi sin operación para un equipo pequeño; costo por uso. Límite: las tareas largas requieren un worker aparte."},
    {"label": "Kubernetes gestionado",
     "description": "Máxima flexibilidad; exige operación continua. Conviene con muchos servicios o equipo de plataforma."},
    {"label": "VM con docker compose",
     "description": "Lo más simple y barato al inicio; sin alta disponibilidad ni escalado automático."}
  ]
}
```

## 5. Registrar la respuesta

Actualiza la fila de la DEC con la sesión (`<prefijo>AAAA-MM-DD`, sufijo `b`,
`c`… si hay varias el mismo día; prefijo por defecto `PO-`). Estados con el
vocabulario configurado:

| Respuesta | Estado | Qué escribir |
|---|---|---|
| Elige la recomendada | `APROBADA (<sesión>)` | La decisión tal cual. |
| Elige otra alternativa | `APROBADA (<sesión>)` | La alternativa elegida. La recomendada descartada va al ADR (Alternativas). |
| "Other" con cambios | `APROBADA con cambios (<sesión>)` | **Condiciones del aprobador:** numeradas, textuales. |
| "Decide tú" | `APROBADA (delegada)` | El principio queda aprobado; los parámetros concretos siguen `PROPUESTA`. |
| Falta información | `PENDIENTE` | Qué falta, quién lo aporta (asesoría legal, negocio, proveedor, cliente) y qué bloquea. Si hace falta, un documento de seguimiento (`product/<TEMA>_FOLLOWUP_DEC-NNN.md`). |
| No ahora | `DIFERIDA` | La fase en que se decidirá. |
| Rechaza la decisión | `RECHAZADA (<sesión>)` | El motivo. |
| Reemplaza una DEC previa | Nueva DEC aprobada; la previa `SUPERSEDED por DEC-NNN` con ~~tachado~~ | Ambas filas se conservan. |

Después de cada ronda:

1. Aplica `references/propagation.md` a cada DEC cambiada.
2. Registra las decisiones derivadas como DEC nuevas (`PROPUESTA`) para el
   siguiente lote.
3. Actualiza la «Última revisión» del registro con la sesión y un resumen de una
   línea.

## 6. Ritmo

- Prioridad de lotes: el orden de los códigos «Bloquea» configurados (por
  defecto `ARQ` → `SETUP` → `MVP` → `—`).
- No más de 3 llamadas seguidas a la herramienta de preguntas sin entregar algo escrito
  (actualizar documentos entre rondas mantiene al aprobador orientado).
- Si el aprobador rechaza o cuestiona una recomendación, no la defiendas en
  bucle: expón el trade-off una vez, registra su decisión y sigue.
- Si dos respuestas entran en conflicto, no elijas tú: abre una DEC que plantee
  el conflicto con una propuesta de resolución.
