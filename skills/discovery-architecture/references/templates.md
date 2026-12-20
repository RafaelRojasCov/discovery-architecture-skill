# Plantillas y escala de detalle

Cada documento empieza con la misma cabecera:

```markdown
# <Título>

> Fuente de verdad de: <qué tipo de información>.
> Estado: PROPUESTA (<fase>, AAAA-MM-DD; <actualizaciones: sesión y resumen>).
> Referencias: F§… · DEC-… · BR-… · <rutas relativas>
```

Reglas de redacción:

- Tablas para todo lo enumerable (reglas, requerimientos, invariantes, estados,
  permisos, columnas). Prosa solo para explicar el porqué.
- Cada fila cita su origen (`F§`, `DEC`, `BR`). Si depende de una DEC no
  aprobada, márcalo en la fila: `**[P: DEC-xxx]**` o `PROPUESTA`.
- Mermaid para context map, C4, clases, estados y secuencias.
- Nombres de entidades y estados: exactamente los de GLOSSARY.
- Lo que el documento **no** cubre se dice explícitamente (sección «No
  pertenece a …» o «Patrones que NO se aplican todavía»).

---

## DECISION_REGISTER.md

```markdown
## Estados
<tabla de estados con significado (vocabulario configurado); lista de sesiones reconocidas>

**Bloquea**: <códigos configurados, p. ej. `ARQ` · `SETUP` · `MVP` · `—`>.

## 1. Decisiones aprobadas
### 1.1 Confirmadas en la especificación fundacional
| ID | Decisión | Fuente | ADR |
|---|---|---|---|
| DEC-001 | <decisión en una frase verificable> | F§n | NNNN |

### 1.2 Aprobadas en <sesión> (<prefijo>AAAA-MM-DD)
| ID | Decisión | Detalle | ADR |
|---|---|---|---|
| DEC-NNN | **<decisión en negrita>** | <alcance, límites, qué reemplaza, «Precisado por DEC-…»> | NNNN |

## 2. Decisiones propuestas y pendientes
Ordenadas por impacto estructural.
### 2.1 <Tema>
| ID | Decisión | Estado | Recomendación | Bloquea | ADR |
|---|---|---|---|---|---|
| DEC-NNN | <pregunta> | PROPUESTA | <recomendación con fundamento y alternativas descartadas> | <código> | NNNN |

## 3. Hipótesis de trabajo (ASM)
| ID | Hipótesis | Cómo se valida | Si es falsa |
|---|---|---|---|
```

Cuando una DEC se aprueba en una ronda, se mueve (o se marca en su fila) con
`**APROBADA (<sesión>)**` y, si aplica, **Condiciones del aprobador:** numeradas.

## FUNCTIONAL_REQUIREMENTS.md

Secciones por área (`## <ÁREA> — <nombre del módulo>`). Una tabla por área:

```markdown
| ID | Requerimiento | Fase | Superficie | Reglas |
|---|---|---|---|---|
| FR-<ÁREA>-001 | <comportamiento observable, una capacidad por fila> | MVP | <superficie> | BR-<ÁREA>-NNN |
```

Leyenda de fase y de superficie (las del proyecto: p. ej. web, móvil, API, CLI,
backend/jobs) en la cabecera. El detalle de la regla vive en BR, no aquí.

## NON_FUNCTIONAL_REQUIREMENTS.md

Por categoría (las que apliquen: SEC seguridad, PRV privacidad, PRF rendimiento,
AVL disponibilidad, SCL escalabilidad, OBS observabilidad, MNT mantenibilidad,
ACC accesibilidad, I18N, CMP compatibilidad, OPS operación y costos; TEN
aislamiento si es multi-tenant; AI si hay componentes de IA):

```markdown
| ID | Requisito (con objetivo medible) | Estado | Verificación |
|---|---|---|---|
| NFR-PRF-001 | p95 < <X> ms en <operación> con <N> usuarios concurrentes | P | <prueba y ambiente> |
```

Las cifras se apoyan en ASM explícitas.

## BUSINESS_RULES.md

```markdown
| ID | Regla | Estado | Fuente |
|---|---|---|---|
| BR-<ÁREA>-001 | <una afirmación verificable sobre el negocio> | A | DEC-NNN |
```

Una regla = una afirmación verificable. Nunca se reutiliza un ID.

## RISKS.md

```markdown
| ID | Riesgo | P | I | Mitigación (numerada, accionable) | Fase |
|---|---|---|---|---|---|
```

Cada mitigación accionable tiene un BL (columna Riesgo del BACKLOG).

## GLOSSARY.md

1. Términos de negocio: `Término (idioma) | Término canónico (EN) | Definición`.
2. Módulos canónicos: `Módulo | Responsabilidad | Entidades`.
3. Catálogo canónico de entidades: `Entidad | Módulo | Alcance (global / por tenant, si aplica) | Descripción`.
4. Estados canónicos por entidad (resumen; el detalle en domain/).

Para crear o renombrar una entidad se modifica primero el GLOSSARY.

## ADR (`adr/NNNN-kebab-case.md`)

```markdown
# ADR-NNNN — <Título>

| Campo | Valor |
|---|---|
| Identificador | ADR-NNNN |
| Título | <corto> |
| Fecha | AAAA-MM-DD |
| Estado | PROPOSED · ACCEPTED (<sesión>) · REJECTED · SUPERSEDED (por ADR-XXXX) |
| Decisiones de negocio relacionadas (DEC) | DEC-XXX (estado) |
| Bloquea | <código configurado> |

## Contexto
Fuerzas en juego. Qué DEC están APROBADAS y cuáles siguen abiertas.
## Problema
Pregunta concreta.
## Alternativas
### A. <Alternativa>
- **Ventajas:** …
- **Desventajas:** …
### B. …  ### C. …
## Decisión
Términos verificables.
## Justificación
Con referencia a NFR, BR, riesgos y principios (KISS, YAGNI, arquitectura evolutiva).
## Consecuencias
- Positivas · Negativas / costos asumidos · Impacto en otros documentos.
## Riesgos
RISK-* que introduce o mitiga.
## Estrategia de evolución
Cómo se revierte. **Disparadores objetivos** para revisar (métricas, umbrales).
## Referencias
```

Se escribe un ADR cuando la decisión es cara de revertir, condiciona varios
módulos, elige entre alternativas con trade-offs reales o implementa una DEC.
Índice en `adr/README.md` con columnas `ID | Título | Estado | DEC | Bloquea`.

## domain/README.md

1. Principios de integración entre módulos (p. ej.: cada módulo dueño exclusivo
   de sus datos; integración síncrona solo cuando se necesita la respuesta;
   asíncrona por eventos para lo que tolera consistencia eventual). Ajusta al
   estilo arquitectónico aprobado.
2. Context map en Mermaid (flecha continua = consulta síncrona; punteada =
   evento).
3. Catálogo de eventos (si hay): `Evento | Publicador | Consumidores | Payload mínimo`.
4. Propiedad de datos por módulo.

## domain/<MÓDULO>.md — escala de referencia

Esta es la plantilla con más peso. Cada documento de dominio tiene estas
secciones (omite solo las que no aplican y dilo). Un documento de dominio bien
hecho permite implementar el módulo sin preguntar: invariantes numeradas,
transiciones de estado completas, casos borde con su respuesta y flujos
críticos con concurrencia e idempotencia.

```markdown
# <Nombre> (`<módulo>` · <Agregado>)

> Fuente de verdad de: modelo, invariantes, estados y casos de uso de <…>.
> Estado / Referencias (F§, DEC, BR-<ÁREA>-*, FR-<ÁREA>-*, documentos vecinos)

## 1. Propósito y alcance
Qué hace. **No pertenece a <módulo>:** lista explícita, con a dónde va cada cosa.

## 2. Decisiones relevantes
| DEC | Contenido | Estado |

## 3. Modelo
Mermaid classDiagram. Luego, por entidad: rol (aggregate root / entidad / VO /
vista), alcance (global o por tenant, si aplica), identidad, y por qué referencia
lo que referencia.

## 4. Invariantes
| # | Invariante | Regla (BR) |

## 5. Estados (si hay ciclo de vida)
Mermaid stateDiagram + tabla `Desde | Evento/acción | Hacia | Quién | Condición | Efectos`.
Si hay varias dimensiones de estado (ciclo de vida, moderación…), una por dimensión
y la regla de visibilidad efectiva que las combina.

## 6. Validaciones / casos borde
Tablas de issues o errores con condición, si bloquea y acción sugerida. Orden de
precedencia cuando aplican varios.

## 7. Casos de uso
| Caso de uso `Nombre(params)` | Actor | FR |

## 8. Eventos
Publicados (con payload mínimo) y consumidos (con la reacción).

## 9. Dependencias (puertos)
| Puerto | Módulo | Uso |

## 10. Aislamiento, autorización y privacidad
Quién puede ejecutar cada caso de uso, quién ve qué, datos sensibles. Si es
multi-tenant: de dónde sale el tenant (nunca del cliente) y qué se responde ante
recursos de otro tenant.

## 11. Secuencias
Mermaid sequenceDiagram de los 1–3 flujos críticos (concurrencia, idempotencia).

## 12. Fase y evolución
MVP / POST / FUT, y qué flag o DEC habilita cada evolución.

## 13. Preguntas abiertas
DEC abiertas o parámetros sin cerrar. Cada una con propuesta.
```

Si `DATA_DRIVEN_ARCHITECTURE.md` está activo, los parámetros configurables que
aparezcan (plazos, límites) se registran en su catálogo canónico con su valor
por defecto.

## DATA_DICTIONARY.md

1. Convenciones globales (nombres, tipos de dinero y tiempo, soft delete,
   auditoría, columnas comunes; si es multi-tenant, la columna de tenant y su
   posición en los índices).
2. Por módulo, por tabla:

```markdown
### `<tabla>` — `<Entidad>` · Mód. <módulo> · <alcance> · <mecanismo de aislamiento si aplica> · <fase>
| Columna | Tipo | Nulo | Restricciones / notas |
|---|---|---|---|
Índices: … · Restricciones: CHECK/UNIQUE parciales · Retención: …
```

ERD.md: un `erDiagram` por módulo, más uno global de alto nivel.

## Interfaces (CONTRACTS.md y API_GUIDELINES.md)

- Guidelines: versionado, formato de error (código estable + mensaje), paginación,
  idempotencia, concurrencia, autenticación.
- Contracts: por superficie (p. ej. pública, administración, integraciones) y módulo:
  `Método | Ruta | Caso de uso | Rol | Fase` (o el equivalente: tópicos y
  esquemas de eventos, comandos de CLI, funciones de SDK). Después, DTO
  conceptuales en el lenguaje del stack. Sección «Campos presentes pero inactivos en el MVP».

## THREAT_MODEL.md

Alcance, activos, actores, límites de confianza (Mermaid), STRIDE por área:

```markdown
| ID | STRIDE | Amenaza | Controles | Verificación |
| TM-001 | <S/T/R/I/D/E> | <amenaza concreta> | <controles> | <cómo se verifica; estándar> |
```

Mapeo a los estándares que apliquen (p. ej. OWASP ASVS, MASVS, API Top 10, LLM
Top 10, ISO 27001, SOC 2), riesgo residual y requisitos previos al lanzamiento.

## ACCESS_CONTROL.md

Principios, roles asignados, capacidades derivadas (no se almacenan como rol),
matriz por acción: `Acción | <rol 1> | <rol 2> | … | Notas` con ✓ / ✗ / condición.
Mínimo privilegio para soporte y casos especiales.

## PRIVACY.md

(Condicional.) Principios, inventario `Dato | Titular | Finalidad | Base legal | Retención |
Dónde`, eliminación de cuenta, exportación, retención, consentimientos,
analítica, encargados y transferencias internacionales, evaluación de impacto.

## ACCEPTANCE_CRITERIA.md

```markdown
| ID | Criterio (Dado / Cuando / Entonces) | Trazabilidad | Suite |
| AC-<ÁREA>-001 | **Dado** …, **cuando** …, **entonces** … | FR-<ÁREA>-NNN · BR-<ÁREA>-NNN | <suite> |
```

Termina con métricas de éxito del primer hito (go/no-go) y matriz de trazabilidad resumida
`FR → BR → AC → suite`.

## ROADMAP.md / BACKLOG.md

- Roadmap: resumen de fases y, por fase: objetivo, entregables, **criterios de
  salida**, decisiones que deben estar cerradas antes de empezar.
- **El avance se mide en requerimientos y funcionalidades, no en tiempo.** Sin
  fechas, duraciones, cronogramas ni diagramas de Gantt. El roadmap muestra:
  - la regla que hace «hecho», «parcial» o «pendiente» a cada FR, BR y NFR (p. ej.
    un FR está hecho cuando sus AC pasan en su suite);
  - por fase, cuántos FR, BR, NFR e ítems de setup hay en cada estado;
  - por slice, sus FR y cuántos están hechos.
- Los hitos de decisión se nombran por evento («al terminar el spike»), no por fecha.
  Lo que mueve el plan son condiciones (un spike que falla, una DEC abierta).
- Si el aprobador pide una estimación de tiempo, se da en la conversación, no en el
  roadmap.
- Backlog por fase y slice vertical:

```markdown
| ID | Ítem | Tipo | Fase | Prio | FR/NFR/BR | ADR | Riesgo | DEC abierta |
| BL-001 | <ítem> | Spike | <fase> | M | NFR-<CAT>-NNN | NNNN | RISK-T-NNN | — |
```

Tipo: Épica, Historia, Técnica, Negocio, Spike. Prioridad MoSCoW. Sección final
«Cobertura de riesgos»: cada RISK con su BL.
