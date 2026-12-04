# Entornos soportados: herramientas y rutas

El skill está escrito sin depender de un entorno. Cuando el texto dice «la
herramienta de preguntas», «lanza un subagente» o «busca en la web», usa el
equivalente del entorno en el que corres. **Comprueba qué herramientas tienes
realmente en la sesión**; no lo deduzcas del nombre del producto.

## 1. Equivalencias de herramientas

| Acción del skill | Claude Code / Cowork | Antigravity (CLI `agy`, App, extensión de VS Code) | Gemini CLI |
|---|---|---|---|
| Preguntar con opciones | `AskUserQuestion` | `ask_question` (o la herramienta de preguntas que exponga) | `ask_user` |
| Lanzar un subagente | `Agent` (parámetro `subagent_type`) | `invoke_subagent` | El subagente aparece como una herramienta con su `name`; el agente principal lo invoca |
| Buscar en la web | `WebSearch` | La búsqueda web del entorno | `google_web_search` |
| Leer una página | `WebFetch` | La lectura web del entorno | `web_fetch` |
| Ejecutar el script | `Bash` | La terminal del entorno | `run_shell_command` |
| Lista de tareas | La lista de tareas del entorno | La del entorno | `write_todos` |

Formato de una pregunta, en cualquier entorno: una decisión por pregunta, un
`header` corto, 2–4 opciones con etiqueta y descripción, la recomendada primera
con `(Recomendada)`. Si la herramienta acepta varias preguntas por llamada,
agrupa hasta 4; si no, haz una por llamada.

**Sin herramienta de preguntas:** pregunta en el chat con opciones numeradas
(la 1 es la recomendada) y espera la respuesta antes de seguir.

## 2. Raíz del skill y del plugin

- `<SKILL_DIR>`: la carpeta que contiene este `SKILL.md`. Todas las rutas
  `references/…` y `scripts/…` son relativas a ella.
- `<PLUGIN_ROOT>`: `<SKILL_DIR>/../..` cuando el skill se instaló como plugin
  (ahí están `agents/`). En Claude Code es `${CLAUDE_PLUGIN_ROOT}`.

Ubicaciones típicas:

| Entorno | Skill | Subagentes |
|---|---|---|
| Claude Code (plugin) | `<plugin>/skills/discovery-architecture/` | `<plugin>/.claude-plugin/agents/` (adaptadores), con el nombre `discovery-architecture:arch-…` |
| Claude Code (manual) | `~/.claude/skills/discovery-architecture/` | `~/.claude/agents/` |
| Antigravity (plugin) | `~/.gemini/config/plugins/discovery-architecture/skills/discovery-architecture/` | `~/.gemini/config/plugins/discovery-architecture/agents/` |
| Gemini CLI | `~/.agents/skills/discovery-architecture/` (o `~/.gemini/skills/`) | `~/.gemini/agents/` |

## 3. Nombres de los subagentes

Los nombres base son `arch-decision-researcher` y `arch-consistency-auditor`.
Algunos entornos les ponen un prefijo (`discovery-architecture:` en un plugin de
Claude Code). Usa el nombre con el que aparezcan en la sesión.

Si no están registrados pero el entorno tiene subagentes genéricos, lanza uno
genérico y dile que lea primero la definición:
`<PLUGIN_ROOT>/agents/arch_decision_researcher.md` o
`<PLUGIN_ROOT>/agents/arch_consistency_auditor.md` (en una instalación manual,
la carpeta de subagentes de la tabla anterior).

## 4. Entornos sin subagentes

Por ejemplo, el Antigravity IDE standalone. El skill sigue funcionando, con
estos cambios (avísalo al usuario al empezar):

- **Investigación:** hazla tú, en el hilo, antes de cada pregunta, siguiendo el
  método y el formato de `agents/arch_decision_researcher.md`. Lotes más
  pequeños (2–4 decisiones) para no agotar el contexto.
- **Auditoría:** ejecuta el script de trazabilidad y aplica tú la lista de
  comprobaciones de `agents/arch_consistency_auditor.md`.
- **Revisión Goldfish (paso 6):** omítela. Una revisión en el mismo contexto no
  es una revisión con ojos frescos. Dilo y sugiere hacerla en un entorno con
  subagentes.

## 5. Limitaciones conocidas

- En Gemini CLI los subagentes no pueden lanzar otros subagentes. Este skill no
  lo necesita: la orquestación es siempre del hilo principal.
- En Claude Cowork los subagentes tampoco anidan: despacha los revisores de EGM
  directamente, sin `egm-synthesizer`.
