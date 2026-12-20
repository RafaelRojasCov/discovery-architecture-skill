# Propagación de decisiones

Cuando una DEC cambia de estado, el cambio se propaga en el mismo turno. Una DEC
aprobada que no llegó a los documentos que la implementan es el error más
frecuente de este proceso.

## Checklist por DEC cambiada

1. **DECISION_REGISTER.md:** fila actualizada (estado, sesión, condiciones). Si
   reemplaza a otra: la anterior queda `SUPERSEDED por DEC-NNN` con ~~tachado~~
   del texto que dejó de valer. Actualiza «Última revisión».
2. **Busca todas las menciones:** `grep -rn "DEC-NNN" docs/` y también las de
   las DEC que reemplaza. Cada mención con estado escrito (`PROPUESTA`,
   `PENDIENTE`) se actualiza.
3. **BR:** crea, modifica o marca `SUPERSEDED` las reglas afectadas; ajusta su
   estado `A`/`P`.
4. **FR / NFR:** ajusta fase (MVP/POST/FUT) y redacción. Si sale del MVP, revisa
   `MVP_SCOPE.md`.
5. **ADR:** actualiza «Contexto» (qué DEC están aprobadas) y «Consecuencias».
   Si el ADR depende de esa DEC y está en `adr/README.md` §5 (DEC pendientes de
   incorporar), muévela a incorporada. **No cambies el estado del ADR** salvo
   aprobación explícita.
6. **domain/:** sección «Decisiones relevantes», invariantes, estados, casos de
   uso y «Preguntas abiertas» del módulo afectado.
7. **database/:** columnas, restricciones e índices que la DEC introduce o
   elimina. Tablas eliminadas del MVP se marcan, no se borran.
8. **api/ (interfaces):** endpoints, eventos o comandos y sus DTO.
9. **security/:** matriz de acceso (nuevas acciones o roles), amenazas nuevas
   (TM), datos personales nuevos (PRIVACY, si está activo).
10. **Documentos condicionales activos** (configuración data-driven,
    multi-tenancy, integraciones, IA, privacidad, regulación…): lo que la
    decisión cambie en ellos, p. ej. parámetros o flags nuevos con su valor por
    defecto.
11. **testing/ACCEPTANCE_CRITERIA.md:** AC nuevos o modificados; marca
    `[P: DEC-xxx]` los que dependen de decisiones abiertas.
12. **roadmap/:** BL nuevos o cambiados; columna «DEC abierta»; criterios de
    salida de fase; conteos de avance por requerimiento (FR, BR y NFR por estado).
13. **RISKS.md:** riesgos que la decisión crea, cierra o cambia de P/I.
14. **Cabeceras:** añade la sesión a la línea «Estado» de cada documento tocado
    (`actualizado AAAA-MM-DD: <resumen>`).

## Reglas

- **No dupliques:** si te ves copiando una regla en otro documento, reemplázala
  por su ID.
- **Cambio de nombre de entidad o estado:** primero GLOSSARY, después
  `grep -rn` del nombre viejo en todo `docs/`.
- **Decisiones derivadas:** si al propagar aparece algo que el aprobador no decidió (un
  plazo, un caso borde, un conflicto), no lo inventes como aprobado: créalo
  como DEC `PROPUESTA` con recomendación y llévalo al siguiente lote.
- **Commit por sesión** (si hay git y el usuario lo pide):
  `docs: decisiones <sesión> (<temas>)`.
