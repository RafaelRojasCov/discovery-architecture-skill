# Mapa de documentos y fuentes de verdad

Cada documento es fuente de verdad de **un** tipo de información; los demás lo
referencian por ID. El árbol tiene una **base** (casi todo proyecto la necesita)
y un **catálogo de documentos condicionales** que se activan en el paso 0.

## 1. Base

```
docs/
├── README.md                     índice maestro, configuración del proceso, prefijos de ID, mapa de fuentes de verdad
├── product/
│   ├── PROJECT_FOUNDATION.md     especificación de entrada, inmutable (F§n)
│   ├── PRD.md                    visión, problema, personas, propuesta de valor, objetivos/no-objetivos, recorridos, métricas
│   ├── DECISION_REGISTER.md      DEC-NNN y ASM-NNN con estado
│   ├── FUNCTIONAL_REQUIREMENTS.md FR-<ÁREA>-NNN con fase y superficie
│   ├── NON_FUNCTIONAL_REQUIREMENTS.md NFR-<CAT>-NNN con objetivo medible y verificación
│   ├── BUSINESS_RULES.md         BR-<ÁREA>-NNN
│   ├── MVP_SCOPE.md              dentro / modelado pero deshabilitado / fuera / dependencias para lanzar (o el primer hito)
│   ├── GLOSSARY.md               lenguaje ubicuo, módulos, entidades y estados canónicos
│   ├── RISKS.md                  RISK-<C|R|T|P>-NNN con probabilidad, impacto, mitigación y fase
│   └── ACCESSIBILITY.md          (si hay interfaz para personas) nivel objetivo decidido por DEC, estándar, alcance por fase, verificación; lo implementan los NFR-ACC
├── architecture/
│   ├── OVERVIEW.md               principios, patrones que NO se aplican aún, módulos, dependencias permitidas, capas, comunicación, flujos clave
│   ├── TECH_STACK.md             stack y comparativas
│   ├── C4_CONTEXT.md / C4_CONTAINERS.md
│   └── INFRASTRUCTURE.md         ambientes, CI/CD, despliegue, observabilidad, costos
├── domain/
│   ├── README.md                 context map, catálogo de eventos (si hay), propiedad de datos por módulo
│   └── <MÓDULO>.md               uno por módulo o subdominio relevante
├── database/                     (si el sistema persiste datos)
│   ├── ERD.md · DATA_DICTIONARY.md · MIGRATION_STRATEGY.md
├── api/                          (o interfaces/: la superficie que el sistema expone)
│   ├── API_GUIDELINES.md · CONTRACTS.md
├── security/
│   ├── THREAT_MODEL.md           TM-NNN, controles, riesgo residual
│   └── ACCESS_CONTROL.md         roles y matriz de autorización
├── testing/
│   ├── STRATEGY.md · ACCEPTANCE_CRITERIA.md
├── adr/
│   ├── README.md · 0000-template.md · NNNN-kebab-case.md
├── roadmap/
│   ├── ROADMAP.md · BACKLOG.md
├── reviews/                      informes de revisión Goldfish y de auditoría
└── runbooks/README.md            vacío hasta la fase de setup
```

## 2. Catálogo de documentos condicionales

Evalúa cada condición en el paso 0. Si es dudosa, pregúntala (con
recomendación). Registra los activos en la configuración del proceso.

| Condición | Documentos que se activan | Contenido mínimo |
|---|---|---|
| Varios clientes/organizaciones comparten la instancia (multi-tenant) | `architecture/MULTI_TENANCY.md` | Modelo de aislamiento, de dónde sale el tenant, aislamiento en datos, caché, colas y archivos, pruebas de aislamiento. |
| Hay usuarios con roles o permisos distintos | `architecture/AUTHORIZATION.md` (+ matriz en `security/ACCESS_CONTROL.md`) | Autenticación, sesiones, modelo de autorización (RBAC/ABAC/ReBAC), dónde se aplica. |
| Se tratan datos personales | `security/PRIVACY.md` | Inventario de datos, finalidades, base legal, retención, derechos, encargados, transferencias. |
| Sector regulado o normas aplicables (salud, finanzas, educación, sector público, tiendas de apps, accesibilidad legal…) | `product/REGULATORY.md` (+ `LEGAL_FOLLOWUP_DEC-NNN.md` por DEC pendiente de asesoría) | Normas, obligaciones, cómo se cumplen, pendientes `LEG-NN`. |
| Mueve dinero o cobra (pagos, facturación, suscripciones) | `domain/PAYMENTS.md` o `BILLING.md` + ADR | Quién custodia los fondos, proveedor, conciliación, idempotencia, reembolsos, impuestos. |
| Monetización o planes con límites | `domain/ENTITLEMENTS.md` (+ código «Bloquea» propio si conviene) | Planes, límites, cómo se evalúan, cambios de plan. |
| Comportamiento configurable sin desplegar (parámetros, feature flags, reglas por cliente) | `architecture/DATA_DRIVEN_ARCHITECTURE.md` | Catálogo canónico de claves con valor por defecto, precedencia, versionado, ciclo de vida de flags. |
| App móvil o desktop | `architecture/FRONTEND.md` (o `MOBILE.md`) | Stack, navegación, offline, actualización, publicación en tiendas. |
| Interfaz web | `architecture/FRONTEND.md` | Arquitectura del cliente; referencia `design/DESIGN_SYSTEM.md` y `product/ACCESSIBILITY.md` en vez de repetirlos. |
| Interfaz para personas (app, web, escritorio, menús y HUD de un juego) | `design/DESIGN_SYSTEM.md` | Tokens (color con contraste mínimo, tipografía, espaciado, radios, elevación, transparencias y desenfoques, movimiento), componentes y sus estados, modo claro/oscuro, iconografía, densidad; cada token se liga a los NFR-ACC que cumple. |
| Marca propia de cara al público | `design/BRAND.md` | Nombre y su registro (pendiente en REGULATORY), logo y usos, paleta y tipografía de marca, voz y tono, qué hereda DESIGN_SYSTEM de la marca. |
| Videojuego, o producto con contenido visual o sonoro propio (personajes, escenarios, ilustración, animación, música) | `design/ART_DIRECTION.md` (+ `design/briefs/` por encargo) | Pilares visuales y sonoros, paleta maestra y colores reservados (jugador, enemigo, peligro), reglas de silueta y legibilidad, escala y resolución, reglas de animación, una ficha por tipo de asset (personajes, enemigos, escenarios, armas y poderes, UI/HUD, VFX, música, SFX), origen y licencia de cada tipo (equipo, encargo, pack, IA), referencias y concept art enlazados, y una checklist de aceptación de assets trazada a AC. El skill no produce concept art: lo pide, estructura el documento y puede redactar los briefs. |
| Componentes de IA/LLM | `architecture/AI.md` + ADR | Modelos y proveedor, prompts y versionado, evaluación, costos y cuotas, datos enviados, seguridad (inyección), fallback, observabilidad. |
| Integraciones con sistemas externos | `architecture/INTEGRATIONS.md` | Por sistema: protocolo, autenticación, contratos, errores, reintentos, idempotencia, SLA, dueño. |
| Procesamiento asíncrono, eventos o colas | sección en OVERVIEW o `architecture/MESSAGING.md` + ADR | Patrón (outbox, broker), garantías de entrega, orden, reintentos, DLQ. |
| Carga o datos con escala relevante | `architecture/SCALABILITY.md` | Escenarios de carga, caché, límites y criterios objetivos para evolucionar. |
| Repositorio con varios paquetes o servicios | `architecture/MONOREPO.md` (o `REPOSITORY.md`) | Estructura, reglas de dependencia, builds afectados. |
| Búsqueda o ranking | `domain/SEARCH.md` + ADR | Motor, indexación, relevancia, consistencia. |
| Contenido generado por usuarios | `domain/MODERATION.md` | Reportes, revisión, sanciones, apelación. |
| Notificaciones a usuarios | `domain/NOTIFICATIONS.md` | Canales, plantillas, preferencias, frecuencia. |
| Pipelines o plataforma de datos/analítica | `architecture/DATA_PLATFORM.md` | Fuentes, linaje, calidad, latencia, retención. |
| Internacionalización (varios idiomas, monedas o zonas horarias) | ADR de dinero, tiempo e i18n | Representación de dinero y fechas, localización. |
| Se trabajará con agentes de código | `architecture/AGENT_SETUP.md` | Configuración propuesta del agente (instrucciones, comandos, permisos) para la fase de setup. |
| Operación con SLA o guardias | `runbooks/` con contenido | Incidentes relevantes y su procedimiento. |

Los documentos de dominio dependen del proyecto: salen de los módulos que
defina el GLOSSARY, no de esta tabla.

## 3. Prefijos de ID

| Prefijo | Tipo | Fuente de verdad |
|---|---|---|
| `F§n` | Sección de la especificación | `product/PROJECT_FOUNDATION.md` |
| `DEC-NNN` | Decisión | `product/DECISION_REGISTER.md` |
| `ASM-NNN` | Hipótesis | `product/DECISION_REGISTER.md` §3 |
| `FR-<ÁREA>-NNN` | Requerimiento funcional | `product/FUNCTIONAL_REQUIREMENTS.md` |
| `NFR-<CAT>-NNN` | Requerimiento no funcional | `product/NON_FUNCTIONAL_REQUIREMENTS.md` |
| `BR-<ÁREA>-NNN` | Regla de negocio | `product/BUSINESS_RULES.md` |
| `RISK-<C\|R\|T\|P>-NNN` | Riesgo (comercial, regulatorio, técnico, producto) | `product/RISKS.md` |
| `LEG-NN` | Pendiente legal | `product/REGULATORY.md` |
| `ADR-NNNN` | Decisión de arquitectura | `adr/` |
| `TM-NNN` | Amenaza | `security/THREAT_MODEL.md` |
| `AC-<ÁREA>-NNN` | Criterio de aceptación | `testing/ACCEPTANCE_CRITERIA.md` |
| `BL-NNN` | Ítem de backlog | `roadmap/BACKLOG.md` |

Las `<ÁREA>` se definen una vez en GLOSSARY (una por módulo, 2–6 letras en el
idioma de los identificadores) y se reutilizan en FR, BR y AC. Si el proyecto
ya tiene IDs propios, se conservan y se mapean (paso 0b).

## 4. Mapa de preguntas → fuente

Copia esta tabla en `docs/README.md` §2, adaptada a los documentos activos:

| Pregunta | Fuente |
|---|---|
| ¿Qué se decidió y en qué estado está? | `product/DECISION_REGISTER.md` |
| ¿Qué regla aplica? | `product/BUSINESS_RULES.md` |
| ¿Qué debe hacer el sistema y en qué fase? | `product/FUNCTIONAL_REQUIREMENTS.md` |
| ¿Qué entra en el primer hito? | `product/MVP_SCOPE.md` |
| ¿Cómo se llama esto? | `product/GLOSSARY.md` |
| ¿Qué calidad se exige? | `product/NON_FUNCTIONAL_REQUIREMENTS.md` |
| ¿Por qué esta tecnología o patrón? | `adr/` |
| ¿Quién puede hacer qué? | `security/ACCESS_CONTROL.md` |
| Agregados, invariantes, estados y eventos de un módulo | `domain/<MÓDULO>.md` |
| Tablas y columnas | `database/DATA_DICTIONARY.md` |
| ¿Qué se acepta como terminado? | `testing/ACCEPTANCE_CRITERIA.md` |
| ¿Qué nivel de accesibilidad se exige? | `product/ACCESSIBILITY.md` |
| ¿Qué tokens y componentes de UI se usan? | `design/DESIGN_SYSTEM.md` |
| ¿Cómo se ve y suena el producto, y cómo se acepta un asset? | `design/ART_DIRECTION.md` |
| ¿Qué viene después? | `roadmap/` |

## 5. Estados

- **DEC:** según el vocabulario configurado (por defecto `APROBADA`,
  `APROBADA con cambios`, `APROBADA (delegada)`, `PROPUESTA`, `PENDIENTE`,
  `DIFERIDA`, `SUPERSEDED`, `RECHAZADA`).
- **BR / NFR:** `A` aprobada · `P` propuesta · `PEND` · `SUPERSEDED`.
- **ADR:** `PROPOSED`, `ACCEPTED (<sesión>)`, `REJECTED`, `SUPERSEDED (por ADR-XXXX)`.
- **Documentos:** `Estado: PROPUESTA (<fase>, fecha)`; `APROBADO (<sesión>)` solo
  con aprobación explícita.
- **Bloquea:** los códigos configurados (por defecto `ARQ` · `SETUP` · `MVP` · `—`).
