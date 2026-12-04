# Integración con EGM (Elephant-Goldfish Model)

Este skill es el **Elefante**: tiene el contexto del proyecto, investiga, propone
y redacta. Los revisores de EGM son los **Goldfish**: leen un documento sin el
historial de la conversación y encuentran supuestos no escritos, ambigüedades y
riesgos.

## Rutas

`${EGM}` = raíz del plugin EGM instalado. Resuélvela según el entorno (no
adivines la versión ni busques otra copia):

| Entorno | Raíz de EGM | Instalar si falta |
|---|---|---|
| Claude Code | `~/.claude/plugins/installed_plugins.json` → `plugins["egm@egm"][0].installPath` | `claude plugin marketplace add google/elephant-goldfish-model` y `claude plugin install egm@egm` |
| Antigravity | `~/.gemini/config/plugins/egm/` | `agy plugin install https://github.com/google/elephant-goldfish-model` |
| Gemini CLI | No soportado por EGM | — |

Si EGM no está instalado, o el entorno no tiene subagentes, sáltate el paso 6 y
díselo al usuario con la línea de instalación.

## Cómo invocar EGM desde aquí

- Los skills de EGM tienen `disable-model-invocation: true`: el entorno no deja
  invocarlos como skill. Para usar uno, **lee su `SKILL.md` y síguelo en este
  mismo hilo** (`${EGM}/skills/egm-review/SKILL.md`, `egm-brainstorm`…).
- Los revisores están registrados como subagentes. Nombres base: `egm-design`,
  `egm-structural`, `egm-style`, `egm-comprehension`, `egm-zoom-out`,
  `egm-implementation-readiness`, `egm-codebase-details`,
  `egm-inventive-catalyst` y el agregador `egm-synthesizer`. En Claude Code
  llevan el prefijo `egm:` (`egm:egm-design`). Lánzalos con la herramienta de
  subagentes del entorno (`references/harnesses.md`).

## Conflicto de reglas de interacción (importante: manda este skill)

`egm-draft` prohíbe recomendar opciones ("Author Decides Architecture": no
ordenar ni marcar una opción por defecto) y `egm-brainstorm` prohíbe opciones
múltiples durante la exploración. Este skill hace lo contrario a propósito:
**recomienda**. Resolución:

- En las rondas de decisión de este skill (paso 3) rige
  `references/question-protocol.md`: la recomendada va primera con
  `(Recomendada)`.
- Mientras sigas un `SKILL.md` de EGM en el hilo (brainstorm o review), rigen
  sus reglas de interacción para sus propias compuertas.
- No uses `egm-draft` para redactar estos documentos: su flujo produce un único
  `design_draft.md` sección por sección; aquí la redacción la hace este skill
  con sus plantillas.

## Paso 0 opcional — Brainstorm del concepto

Si no hay especificación de entrada o es muy delgada, ofrece al usuario seguir
`${EGM}/skills/egm-brainstorm/SKILL.md` para obtener `concepts_brief.md` y usarlo
como base de `PROJECT_FOUNDATION.md`.

## Paso 6 — Revisión Goldfish de documentos de arquitectura

Elige 3–6 documentos por riesgo (ver SKILL.md, paso 6), no por nombre. Dos modos:

### A. Revisión completa (un documento crítico)

Sigue `${EGM}/skills/egm-review/SKILL.md` en el hilo con `TargetFile` = el
documento y `GoldfishContext` = los documentos que cita (GLOSSARY,
DECISION_REGISTER, BR del área). Adecuado para el documento de mayor riesgo
(el que más bloquea o más documentos citan).

### B. Revisión dirigida en paralelo (varios documentos)

Por cada documento, lanza en un solo mensaje:

| Revisor | Para qué | Estándar a pasar |
|---|---|---|
| `egm-design` | Fallas de diseño, acoplamiento, alternativas ignoradas | `${EGM}/resources/document_standards/feature-spec-standard.md` |
| `egm-comprehension` | Lector ingenuo: ¿se entiende sin la conversación? | — |
| `egm-zoom-out` | Simplicidad y alcance (YAGNI) | `${EGM}/resources/document_standards/zoom-out-standard.md` |
| `egm-implementation-readiness` | ¿Se puede implementar sin preguntar? (domain/, DATA_DICTIONARY, CONTRACTS) | `${EGM}/resources/document_standards/implementation-readiness-standard.md` |

Prompt para cada revisor (rutas absolutas siempre):

```
Revisa el documento <ruta absoluta>.
Tipo de proyecto: <1 línea>.
Contexto de referencia (léelo, es la línea base): <rutas absolutas de GLOSSARY,
DECISION_REGISTER, BR, documentos citados>.
Estándar: <ruta absoluta del estándar, si aplica>.
El documento está en <idioma>; los identificadores (DEC-, BR-, FR-, ADR-) son
estables y cada uno tiene una única fuente de verdad. Las decisiones marcadas
PROPUESTA o PENDIENTE no están aprobadas: señala dónde el documento las trata
como aprobadas.
Devuelve hallazgos con severidad, ubicación (sección) y propuesta concreta.
```

Después:

1. Deduplica y escribe `docs/reviews/AAAA-MM-DD-<tema>.md` con: hallazgos por
   severidad, documento y sección, y propuesta.
2. Clasifica cada hallazgo: **mecánico** (lo corriges), **requiere decisión**
   (DEC nueva `PROPUESTA` → paso 3) o **descartado** (con razón).
3. En el chat: ruta del informe y 2–3 hallazgos clave. Pregunta qué abordar.
