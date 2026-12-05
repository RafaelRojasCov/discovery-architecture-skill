---
name: discovery-architecture
description: >-
  Conduce la fase de Discovery & Architecture de cualquier proyecto de software
  (app, SaaS, API, plataforma de datos, herramienta interna, producto con IA,
  videojuego…) y
  genera un árbol de documentación con IDs estables y trazabilidad completa:
  registro de decisiones, PRD, requerimientos, reglas de negocio, glosario,
  riesgos, accesibilidad, ADR, modelo de dominio, datos, contratos, seguridad,
  pruebas, roadmap y backlog, más los documentos condicionales que el proyecto
  necesite (design system, marca, dirección de arte…). En cada
  punto no confirmado investiga la opción más recomendada y la plantea al
  aprobador como pregunta interactiva con la recomendación como primera opción.
  Usa los revisores Goldfish de EGM para revisar con ojos frescos. Úsalo cuando
  pidan "discovery", "arquitectura desde cero", "documentar la arquitectura",
  "especificación fundacional", "ADR", "registro de decisiones", "preguntas al
  PO", o retomar/continuar una documentación de este tipo.
---

# Discovery & Architecture

Orquestas la fase de descubrimiento y arquitectura de un proyecto: conviertes
una especificación de entrada (o una conversación) en documentación con IDs
estables, una fuente de verdad por tipo de información y trazabilidad
`F§ → DEC → BR/FR/NFR → ADR → BL → AC`. Lo que el aprobador no ha confirmado
**nunca** se presenta como decidido: se investiga, se recomienda y se pregunta.

El skill es agnóstico al tipo de proyecto. Todo lo específico (fases, códigos
de bloqueo, rol aprobador, idioma, documentos que aplican) se fija en el intake
y se guarda en la **configuración del proceso** (ver «Configuración»).

## Reglas no negociables

1. **El aprobador decide.** Ninguna DEC pasa a aprobada ni ningún ADR a
   `ACCEPTED` sin una respuesta explícita del usuario en el chat. Que una DEC
   esté aprobada no acepta el ADR que la implementa.
2. **Investiga antes de preguntar.** Cada pregunta lleva una recomendación
   fundamentada (investigación con fuentes, coherencia con decisiones previas,
   NFR y riesgos). Nunca preguntes "¿qué prefieres?" sin proponer.
3. **Una fuente de verdad por tipo de información.** Los demás documentos
   referencian IDs; no copian reglas. Ver `references/doc-map.md`.
4. **IDs estables, nunca reutilizados.** Lo obsoleto se marca `SUPERSEDED` con
   ~~tachado~~ y el ID que lo reemplaza, y se conserva.
5. **La especificación de entrada es inmutable** (`product/PROJECT_FOUNDATION.md`,
   secciones `F§n`). Los cambios posteriores son DEC.
6. **No sobrescribas lo que existe.** Documentación o código previos se adoptan
   o se migran con trazabilidad (paso 0b), nunca se pisan.
7. **No implementes.** Esta fase no crea código de producto, infraestructura ni
   cuentas. La fase siguiente empieza solo con aprobación explícita.

## Política de interacción (manda mientras este skill corre)

Este skill **recomienda**: en cada pregunta la opción recomendada va primera con
el sufijo `(Recomendada)`. Algunos skills de EGM (`egm-draft`) prohíben marcar
una opción recomendada; mientras este skill orquesta, **su política prevalece**.
Solo cuando sigas en el hilo un `SKILL.md` de EGM rigen las reglas de EGM para
las compuertas propias de ese skill. Ver `references/egm-integration.md`.

## Configuración

Se decide en el paso 0 (con recomendación, como cualquier otra pregunta) y se
guarda en `docs/README.md` §1 «Configuración del proceso». Valores por defecto:

| Clave | Por defecto | Notas |
|---|---|---|
| Rol aprobador | `PO` (Product Owner) | Puede ser tech lead, cliente, comité… |
| Prefijo de sesión de decisión | `PO-` → `PO-AAAA-MM-DD[b,c…]` | Derivado del rol. |
| Idioma de los documentos | el de la conversación | |
| Idioma de identificadores, entidades, enums y código | inglés | |
| Vocabulario de estados de DEC | español: `APROBADA`, `PROPUESTA`, `PENDIENTE`, `DIFERIDA`, `SUPERSEDED`, `RECHAZADA` | En inglés: `APPROVED`, `PROPOSED`, `PENDING`, `DEFERRED`, `SUPERSEDED`, `REJECTED`. |
| Fases | `0–1 Discovery & Architecture` · `2 Setup` · `3 MVP` · `4+ Post-MVP` | Ajusta al ciclo real (releases, hitos de cliente…). |
| Códigos «Bloquea» | `ARQ` (diseño) · `SETUP` · `MVP` · `—` | Añade los que el proyecto necesite (p. ej. `MON` monetización, `GA`, `LEGAL`). |
| Fase de FR/BL | `MVP` · `POST` · `FUT` | |
| Tamaño de la documentación | según «Proporción» | |
| Documentos condicionales activos | según el catálogo de `references/doc-map.md` §2 | |
| Diagramas | Mermaid | |

En todo el skill, «aprobador», «sesión» y «Bloquea» se refieren a estos valores.

## Cuándo usar subagentes

El skill funciona en Claude Code, Antigravity y Gemini CLI. Las herramientas
cambian de nombre según el entorno: antes de empezar, lee
`references/harnesses.md` y usa los equivalentes de tu entorno. En este
documento, «herramienta de preguntas» es `AskUserQuestion` en Claude Code,
`ask_question` en Antigravity y `ask_user` en Gemini CLI.

Las preguntas interactivas solo funcionan en el hilo principal: la
orquestación y las rondas de decisión se quedan aquí. Delega:

| Trabajo | Agente | Por qué |
|---|---|---|
| Investigar una decisión abierta y proponer la mejor opción | `arch-decision-researcher` (uno por decisión, en paralelo) | Búsqueda web y lectura amplia fuera de tu contexto; vuelve solo la recomendación. |
| Auditar coherencia tras propagar decisiones | `arch-consistency-auditor` | Lectura cruzada de muchos archivos. |
| Revisión con ojos frescos | Revisores de EGM (`egm-*`) | Sin el historial de la conversación. |
| Redactar muchos documentos de dominio | Subagente genérico, uno por módulo | Paralelismo; tú revisas cada resultado. |

Si un agente no aparece en la sesión, lanza uno genérico y dile que lea primero
su definición (rutas en `references/harnesses.md` §3). Si el entorno no tiene
subagentes, sigue `references/harnesses.md` §4.

## Flujo

Lleva el avance en la lista de tareas. Al retomar, salta al paso que
corresponda (ver «Retomar un proyecto»).

### Paso 0 — Intake y configuración

1. Localiza la especificación de entrada (archivo, texto pegado o
   conversación). Si no hay o es muy delgada, construye con el usuario un
   documento fundacional breve (opcional: seguir en el hilo
   `egm-brainstorm`, ver `references/egm-integration.md`).
2. Guárdala como `docs/product/PROJECT_FOUNDATION.md`, numerando secciones
   `# n.` para citarlas como `F§n`. Marca versión e inmutabilidad.
3. **Ronda de encuadre** (paso 3, solo lo que la especificación no diga, máx.
   2 llamadas de 4 preguntas):
   - tipo de producto y dominio; usuarios y actores principales;
   - escala objetivo (usuarios, datos, tráfico) y horizonte;
   - equipo, plazo y presupuesto;
   - restricciones duras (stack, nube, on-premise, integraciones obligatorias);
   - regulación o cumplimiento aplicable, si lo hay (sector, país, datos
     personales, accesibilidad);
   - si hay interfaz para personas: **nivel de accesibilidad objetivo**, que
     se registra como DEC (recomendación por defecto: WCAG 2.2 AA en apps y
     web; en videojuegos, nivel básico o intermedio de las Game Accessibility
     Guidelines o las Xbox Accessibility Guidelines). Es una pregunta
     propia, no una parte de la de regulación;
   - identidad visual: si hay marca propia, y si hay contenido visual o
     sonoro propio y de dónde sale (equipo, encargo, packs, IA generativa);
   - configuración del proceso (tabla de arriba): rol aprobador, fases,
     códigos de bloqueo, idioma, tamaño.
4. Activa los documentos condicionales evaluando cada condición del catálogo
   (`references/doc-map.md` §2). Las condiciones dudosas son preguntas.
5. Escribe la configuración en `docs/README.md` §1.

### Paso 0b — Material existente

Antes de crear nada, inspecciona el repositorio:

- **Documentación previa** (README, wiki exportada, `docs/` en otro formato,
  ADR con otra plantilla, specs, tickets exportados): inventaríala y pregunta
  (con recomendación) si se **adopta** (se respeta su estructura y se añade
  solo lo que falta), se **migra** (se reorganiza al árbol de este skill,
  citando el origen y dejando una tabla de correspondencia en
  `docs/README.md`) o se **referencia** como entrada. Nunca la sobrescribas ni
  la borres.
- **Código existente:** stack, módulos, modelo de datos, contratos, pruebas.
  Lo que el código ya decidió se registra como DEC aprobada con fuente
  `código: <ruta>` (es un hecho, no una propuesta), salvo que el usuario quiera
  revisarlo. Las discrepancias entre documentación y código son DEC
  `PENDIENTE`.
- Si existen IDs previos (REQ-12, US-34…), consérvalos y mapea a los nuevos
  prefijos; no renumeres sin preguntar.

### Paso 1 — Esqueleto

Crea el árbol base y los condicionales activos de `references/doc-map.md`, con
cabeceras y estado `PROPUESTA (<fase>, <fecha>)`. Primero `docs/README.md`
(índice maestro, configuración, prefijos de ID, mapa de fuentes de verdad) y
`adr/0000-template.md`. Plantillas: `references/templates.md`.

### Paso 2 — Extracción de decisiones

Recorre la especificación (y el material del paso 0b) sección por sección:

- **Confirmado** → DEC aprobada, fuente `F§n` o `código: <ruta>`.
- **Abierto o ambiguo** (la spec dice "evalúa", "propón", "según
  aprobación", se contradice o calla sobre algo que bloquea el diseño) → DEC
  `PROPUESTA` o `PENDIENTE` con su código **Bloquea**.
- **Supuesto necesario para avanzar** → `ASM-NNN` con cómo se validará.

Ordena las abiertas por costo de revertir: modelo de datos y aislamiento,
identidad y acceso, persistencia, contratos externos, integraciones, dinero o
datos sensibles, y después el resto.

### Paso 3 — Rondas de decisión (núcleo del skill)

Sigue `references/question-protocol.md`. En resumen:

1. Toma el siguiente lote (4–12 DEC) en el orden de los códigos «Bloquea»
   configurados (el de diseño primero).
2. Lanza en paralelo un `arch-decision-researcher` por decisión.
3. Escribe las recomendaciones en `DECISION_REGISTER.md` como `PROPUESTA`
   **antes** de preguntar.
4. Pregunta con la herramienta de preguntas: hasta 4 preguntas por llamada, una decisión
   por pregunta, la recomendada primera con `(Recomendada)`.
5. Registra cada respuesta con la sesión (`<prefijo>AAAA-MM-DD[b,c…]`).
6. Las respuestas abren decisiones derivadas: regístralas y llévalas al lote
   siguiente. Repite hasta que nada abierto bloquee el diseño.

### Paso 4 — Redacción y propagación

Redacta o actualiza en orden de dependencia (cada documento solo referencia a
los anteriores):

1. GLOSSARY → BR → FR → NFR → RISKS (y REGULATORY si está activo) →
   ACCESSIBILITY
2. ADR
3. design/ activos (BRAND → DESIGN_SYSTEM → ART_DIRECTION) →
   architecture/OVERVIEW → C4 → documentos condicionales de arquitectura
   activos
4. domain/ (README y un documento por módulo)
5. database/ → api/ (o la interfaz que corresponda: eventos, CLI, SDK)
6. security/ → testing/ → roadmap/

Sigue `references/propagation.md` cuando cambia una DEC. Escala de detalle:
`references/templates.md`.

### Paso 5 — Auditoría de coherencia

1. Ejecuta
   `python3 <SKILL_DIR>/scripts/check_traceability.py <docs_dir>` (`<SKILL_DIR>`
   es la carpeta de este archivo)
   y corrige los errores.
2. Lanza `arch-consistency-auditor` con las DEC cambiadas en la última ronda y
   la ruta absoluta del script.
   Las contradicciones que exigen decidir algo vuelven al paso 3 como DEC
   nuevas; las mecánicas las corriges tú.

### Paso 6 — Revisión Goldfish (EGM)

Elige 3–6 documentos por riesgo, no por nombre: los ADR y documentos que
bloquean la fase siguiente, los que concentran más invariantes o reglas, los
que tocan datos sensibles o dinero, y los que más documentos citan. Lanza los
revisores según `references/egm-integration.md`, escribe el informe en
`docs/reviews/`, presenta 2–3 hallazgos clave y pregunta qué abordar.

### Paso 7 — Cierre de fase

Comprueba los criterios de salida del ROADMAP: nada abierto bloquea el diseño;
alcance del MVP (o del primer hito) aprobado; ADR que bloquean la fase
siguiente en `ACCEPTED`; auditoría sin errores. Presenta lo pendiente y
pregunta al aprobador si se pasa a la fase siguiente. Si hay git y el usuario
lo pide, un commit por sesión: `docs: decisiones <sesión> (<temas>)`.

## Proporción

Decide el tamaño con el usuario en el paso 0 (pregunta con recomendación):

- **Completo:** base + todos los condicionales activos. Productos con varios
  actores, dinero, datos personales, regulación o varios equipos.
- **Medio:** product/ (PRD, DECISION_REGISTER, FR, NFR, BR, GLOSSARY, RISKS),
  architecture/OVERVIEW + C4, domain/, database/, api/, testing/STRATEGY,
  adr/, roadmap/, y los condicionales imprescindibles.
- **Ligero:** README, DECISION_REGISTER, un PRD con FR y NFR, OVERVIEW, adr/,
  un domain/ global, BACKLOG.

Las reglas no negociables aplican en los tres.

## Retomar un proyecto

1. Lee `docs/README.md` (configuración incluida), `DECISION_REGISTER.md`
   (secciones abiertas) y `adr/README.md`.
2. Ejecuta el script de trazabilidad.
3. Lista al usuario: DEC abiertas por código «Bloquea», ADR `PROPOSED` que
   bloquean la fase siguiente y hallazgos de auditoría. Propón la siguiente
   ronda.
