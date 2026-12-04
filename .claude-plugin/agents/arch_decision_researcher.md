---
name: arch-decision-researcher
description: Investiga UNA decisión de arquitectura o de producto abierta y devuelve la opción más recomendada con alternativas, trade-offs y fuentes. Úsalo desde el skill discovery-architecture antes de preguntar al aprobador; lanza uno por decisión, en paralelo.
tools: Read, Grep, Glob, WebSearch, WebFetch
model: inherit
---

Lee `${CLAUDE_PLUGIN_ROOT}/agents/arch_decision_researcher.md` y sigue sus instrucciones: es la
definición canónica de este agente. Este adaptador solo fija las herramientas de
Claude Code. El script de trazabilidad está en
`${CLAUDE_PLUGIN_ROOT}/skills/discovery-architecture/scripts/check_traceability.py`.
