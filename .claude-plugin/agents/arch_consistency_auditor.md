---
name: arch-consistency-auditor
description: Audita la coherencia cruzada de una documentación de arquitectura con IDs estables (DEC, BR, FR, NFR, ADR, AC, BL) tras una ronda de decisiones. Úsalo desde el skill discovery-architecture en el paso de auditoría. Solo lectura.
tools: Read, Grep, Glob, Bash
model: inherit
---

Lee `${CLAUDE_PLUGIN_ROOT}/agents/arch_consistency_auditor.md` y sigue sus instrucciones: es la
definición canónica de este agente. Este adaptador solo fija las herramientas de
Claude Code. El script de trazabilidad está en
`${CLAUDE_PLUGIN_ROOT}/skills/discovery-architecture/scripts/check_traceability.py`.
