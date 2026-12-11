# Discovery & Architecture

[English](README.md) · **Español (Chile)**

[![As seen on Open Source Alternatives](https://www.opensourcealternatives.to/badge-osa.svg)](https://www.opensourcealternatives.to)

Skill para agentes de código que conduce la fase de **Discovery & Architecture**
de cualquier proyecto de software y genera documentación con trazabilidad
completa: registro de decisiones, PRD, requerimientos funcionales y no
funcionales, reglas de negocio, glosario, riesgos, accesibilidad, ADR, modelo de
dominio, datos, contratos, seguridad, pruebas, roadmap y backlog, más los
documentos que el proyecto necesite (multi-tenant, pagos, IA, integraciones,
regulación, design system, marca, dirección de arte para videojuegos…).

En cada punto no confirmado, el agente **investiga la opción más recomendada** y
la plantea como pregunta interactiva, con la recomendación como primera opción.
Nada se da por aprobado sin una respuesta explícita.

Funciona en **Claude Code**, **Antigravity** y **Gemini CLI**. Puede usar los
revisores de [EGM](https://github.com/google/elephant-goldfish-model) para
revisar los documentos con ojos frescos (opcional).

> **Idioma.** Las instrucciones del skill están escritas en español. Los
> documentos que genera siguen el idioma de tu conversación (es una de las
> configuraciones que se fijan al inicio del proceso), así que puedes trabajar en
> español o en inglés. Los identificadores, entidades, enums y el código van en
> inglés por defecto.

## Instalación

### Claude Code (plugin)

```sh
claude plugin marketplace add RafaelRojasCov/discovery-architecture-skill
claude plugin install discovery-architecture@discovery-architecture
```

Con un clon local: `claude plugin marketplace add /ruta/al/clon`.

### Antigravity (CLI `agy`, App, extensión de VS Code)

```sh
agy plugin install https://github.com/RafaelRojasCov/discovery-architecture-skill
```

Sin `agy`: clona el repo y ejecuta `./install.sh antigravity` (copia el plugin a
`~/.gemini/config/plugins/discovery-architecture/`). Recarga la ventana.

El Antigravity IDE standalone no expone subagentes: el skill funciona, pero
investiga en el mismo hilo y omite la revisión con EGM.

### Gemini CLI

```sh
git clone https://github.com/RafaelRojasCov/discovery-architecture-skill
cd discovery-architecture-skill
./install.sh gemini
```

Instala el skill en `~/.agents/skills/` y los subagentes en `~/.gemini/agents/`.
Comprueba con `/skills` en una sesión nueva.

### Instalación manual en Claude Code (sin plugin)

```sh
./install.sh claude
```

`install.sh` acepta `--dry-run`. Si un destino ya existe, lo mueve a
`~/.discovery-architecture-backups/<fecha>/`; nunca borra nada.

### EGM (opcional, para la revisión Goldfish)

- Claude Code: `claude plugin marketplace add google/elephant-goldfish-model` y
  `claude plugin install egm@egm`
- Antigravity: `agy plugin install https://github.com/google/elephant-goldfish-model`
- Gemini CLI: EGM no lo soporta; el skill omite ese paso.

## Uso

Abre el agente en la carpeta del proyecto (vacía o con código) y pide:

- «Haz el discovery y la arquitectura de esta aplicación» (adjunta la
  especificación si la tienes), o
- «Retoma el discovery de este proyecto».

En Claude Code también puedes escribir `/discovery-architecture`.

El agente:

1. Fija contigo la configuración del proceso (rol aprobador, fases, códigos de
   bloqueo, idioma, tamaño de la documentación) y qué documentos aplican.
2. Revisa el código y la documentación que ya existan (los adopta o migra, nunca
   los sobrescribe).
3. Extrae las decisiones abiertas, las investiga y te las pregunta por lotes.
4. Redacta y propaga cada decisión a todos los documentos afectados.
5. Audita la coherencia con `scripts/check_traceability.py` y un subagente.
6. Opcionalmente, pide una revisión con EGM.

Verificación independiente de la trazabilidad:

```sh
python3 skills/discovery-architecture/scripts/check_traceability.py <ruta>/docs
```

## Estructura

```
plugin.json                      manifiesto portable (Antigravity)
.claude-plugin/                  manifiesto, marketplace y adaptadores de agentes para Claude Code
agents/                          definición canónica de los subagentes (todos los entornos)
skills/discovery-architecture/   SKILL.md, references/ y scripts/
install.sh                       instalación manual por entorno
```

Para cambiar el comportamiento edita solo `skills/` y `agents/`; los
adaptadores de `.claude-plugin/agents/` solo fijan herramientas.

## Idiomas de la documentación

- [English](README.md) (principal)
- [Español (Chile)](README.es-CL.md) (secundario)

## Licencia

MIT © 2026 Rafael Rojas. Ver [LICENSE](LICENSE).
