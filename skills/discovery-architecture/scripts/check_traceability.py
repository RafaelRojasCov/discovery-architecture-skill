#!/usr/bin/env python3
"""Check ID integrity and traceability in a Discovery & Architecture docs tree.

Usage: check_traceability.py <docs_dir> [--json] [--strict] [--session-prefix=PO-]

The session prefix is read from docs/README.md (a line containing
"Prefijo de sesión" or "Session prefix" followed by a `backticked` value);
--session-prefix overrides it. Default: PO-. DEC states are recognised in
Spanish and English.

An ID is *defined* when it is the first cell of a table row whose header's first
cell is "ID", inside the ID's source-of-truth file (ADR: one file per ADR).
Every other occurrence is a *reference*.

Reports:
  errors   - references to undefined IDs, duplicate definitions, ADR files
             missing from the index (or vice versa), ADR ACCEPTED without a
             decision session in the index.
  warnings - SUPERSEDED decisions without a replacement, ADR status mismatch
             between file and index, prefixes with no source file.
  stats    - counts per prefix, DEC by state, open DEC by "Bloquea".

Exit code 1 if there are errors (or warnings with --strict).
"""
from __future__ import annotations

import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

# prefix -> (regex, source-of-truth basename)
PREFIXES = {
    "DEC": (r"(?<![A-Za-z0-9-])DEC-\d{3}\b", "DECISION_REGISTER.md"),
    "ASM": (r"(?<![A-Za-z0-9-])ASM-\d{3}\b", "DECISION_REGISTER.md"),
    "FR": (r"(?<![A-Za-z0-9-])FR-[A-Z0-9]{2,6}-\d{3}\b", "FUNCTIONAL_REQUIREMENTS.md"),
    "NFR": (r"(?<![A-Za-z0-9-])NFR-[A-Z0-9]{2,6}-\d{3}\b", "NON_FUNCTIONAL_REQUIREMENTS.md"),
    "BR": (r"(?<![A-Za-z0-9-])BR-[A-Z0-9]{2,6}-\d{3}\b", "BUSINESS_RULES.md"),
    "RISK": (r"(?<![A-Za-z0-9-])RISK-[CRTP]-\d{3}\b", "RISKS.md"),
    "AC": (r"(?<![A-Za-z0-9-])AC-[A-Z0-9]{2,6}-\d{3}\b", "ACCEPTANCE_CRITERIA.md"),
    "BL": (r"(?<![A-Za-z0-9-])BL-\d{3}\b", "BACKLOG.md"),
    "TM": (r"(?<![A-Za-z0-9-])TM-\d{3}\b", "THREAT_MODEL.md"),
}
ADR_RE = re.compile(r"(?<![A-Za-z0-9-])ADR-(\d{4})\b")
ADR_FILE_RE = re.compile(r"^(\d{4})-[a-z0-9-]+\.md$")
DEC_STATES = ["SUPERSEDED", "APROBADA", "PENDIENTE", "DIFERIDA", "PROPUESTA", "RECHAZADA",
              "APPROVED", "PENDING", "DEFERRED", "PROPOSED", "REJECTED"]
OPEN_STATES = {"PROPUESTA", "PENDIENTE", "PROPOSED", "PENDING"}
APPROVED_SECTION_RE = re.compile(r"^##+\s*1[.\s]")
ADR_STATES = ["SUPERSEDED", "ACCEPTED", "REJECTED", "PROPOSED"]


def split_row(line: str) -> list[str]:
    body = line.strip()
    if body.startswith("|"):
        body = body[1:]
    if body.endswith("|"):
        body = body[:-1]
    # split on unescaped pipes
    return [c.strip() for c in re.split(r"(?<!\\)\|", body)]


def is_separator(line: str) -> bool:
    return bool(re.match(r"^\s*\|?\s*:?-{2,}", line)) and set(line.strip()) <= set("|-: ")


ORPHAN_ROWS: list[int] = []  # first line of each table block that has no header


def iter_tables(text: str):
    """Yield (line_no, header_cells, row_cells, section_heading) for every table row.

    Rows that follow a blank line without their own header/separator do not
    render as a table in GitHub Markdown. They are still parsed with the last
    header of the same section, and their first line is recorded in ORPHAN_ROWS.
    """
    ORPHAN_ROWS.clear()
    lines = text.splitlines()
    header = None
    last_header = None
    in_table = False
    section = ""
    for i, line in enumerate(lines):
        if line.startswith("#"):
            section = line.strip()
            last_header = None
        if not line.lstrip().startswith("|"):
            in_table = False
            header = None
            continue
        if is_separator(line):
            continue
        nxt = lines[i + 1] if i + 1 < len(lines) else ""
        if not in_table and is_separator(nxt):
            header = last_header = split_row(line)
            in_table = True
            continue
        if not in_table:
            in_table = True
            if last_header is not None:
                header = last_header
                ORPHAN_ROWS.append(i + 1)
        if header is not None:
            yield i + 1, header, split_row(line), section


def first_state(text: str, states: list[str]) -> str | None:
    for s in states:
        if re.search(rf"\b{s}\b", text):
            return s
    return None


def main(argv: list[str]) -> int:
    args = [a for a in argv[1:] if not a.startswith("--")]
    as_json = "--json" in argv
    strict = "--strict" in argv
    if not args:
        print(__doc__)
        return 2
    root = Path(args[0]).expanduser().resolve()
    if not root.is_dir():
        print(f"No es un directorio: {root}")
        return 2

    files = sorted(p for p in root.rglob("*.md") if "node_modules" not in p.parts)
    texts = {p: p.read_text(encoding="utf-8", errors="replace") for p in files}
    by_name = defaultdict(list)
    for p in files:
        by_name[p.name].append(p)

    errors: list[str] = []
    warnings: list[str] = []
    defined: dict[str, dict[str, tuple[Path, int]]] = defaultdict(dict)
    dec_state: dict[str, str] = {}
    dec_block: dict[str, str] = {}

    rel = lambda p: str(p.relative_to(root))  # noqa: E731

    session_prefix = next((a.split("=", 1)[1] for a in argv if a.startswith("--session-prefix=")), None)
    if session_prefix is None:
        readme = root / "README.md"
        m = re.search(r"(?:Prefijo de sesi[oó]n|Session prefix)[^`\n]*`([^`]+)`", texts.get(readme, ""))
        session_prefix = m.group(1).split("AAAA")[0].split("YYYY")[0] if m else "PO-"

    # --- definitions -------------------------------------------------------
    for prefix, (pattern, source) in PREFIXES.items():
        sources = by_name.get(source, [])
        if not sources:
            warnings.append(f"{prefix}: no existe {source}; no se validan sus referencias.")
            continue
        rx = re.compile(pattern)
        for src in sources:
            for ln, header, cells, section in list(iter_tables(texts[src])):
                if not header or header[0].strip("*` ").upper() != "ID" or not cells:
                    continue
                m = rx.search(cells[0])
                if not m:
                    continue
                ident = m.group(0)
                if ident in defined[prefix]:
                    prev = defined[prefix][ident]
                    errors.append(
                        f"{ident} definido dos veces: {rel(prev[0])}:{prev[1]} y {rel(src)}:{ln}"
                    )
                    continue
                defined[prefix][ident] = (src, ln)
                if prefix == "DEC":
                    row = dict(zip([h.strip("* ").lower() for h in header], cells))
                    state_cell = row.get("estado")
                    if state_cell:
                        st = first_state(state_cell, DEC_STATES)
                    else:
                        st = first_state(cells[0] + " " + (cells[1] if len(cells) > 1 else ""), ["SUPERSEDED"])
                        if not st:
                            st = "APROBADA" if APPROVED_SECTION_RE.match(section) else first_state(" ".join(cells), DEC_STATES)
                    dec_state[ident] = st or "?"
                    if not st:
                        warnings.append(
                            f"{ident}: estado no estándar ({rel(src)}:{ln}); usa uno de {', '.join(DEC_STATES)}."
                        )
                    dec_block[ident] = row.get("bloquea", "").strip()
                    full = " ".join(cells)
                    if dec_state[ident] == "SUPERSEDED" and not re.search(r"SUPERSEDED\W+(por|by)\b", full):
                        warnings.append(f"{ident} SUPERSEDED sin indicar el reemplazo ({rel(src)}:{ln}).")

    # --- tables that will not render -----------------------------------------
    for p, text in texts.items():
        list(iter_tables(text))
        for ln in ORPHAN_ROWS:
            warnings.append(
                f"{rel(p)}:{ln}: filas de tabla sin cabecera tras una línea en blanco "
                "(no se renderizan como tabla); quita la línea en blanco o repite la cabecera."
            )

    # --- ADR ---------------------------------------------------------------
    adr_files: dict[str, Path] = {}
    adr_dirs = [p for p in root.rglob("adr") if p.is_dir()]
    for d in adr_dirs:
        for p in d.iterdir():
            m = ADR_FILE_RE.match(p.name)
            if m:
                adr_files[m.group(1)] = p
    adr_index: dict[str, str] = {}
    for d in adr_dirs:
        readme = d / "README.md"
        if readme in texts:
            for ln, header, cells, _ in iter_tables(texts[readme]):
                if header and header[0].strip("* ").upper() == "ID" and cells:
                    m = re.search(r"\b(\d{4})\b", cells[0])
                    if m:
                        status = cells[2] if len(cells) > 2 else ""
                        adr_index[m.group(1)] = status
                        st = first_state(status, ADR_STATES)
                        if st == "ACCEPTED" and session_prefix not in status:
                            errors.append(f"ADR-{m.group(1)} ACCEPTED en el índice sin sesión {session_prefix}… ({rel(readme)}:{ln}).")
    for num, path in adr_files.items():
        if num == "0000":
            continue
        if adr_index and num not in adr_index:
            errors.append(f"ADR-{num} ({rel(path)}) no está en el índice adr/README.md.")
        m = re.search(r"\|\s*Estado\s*\|([^\n]*)", texts.get(path, ""))
        file_state = first_state(m.group(1), ADR_STATES) if m else None
        idx_state = first_state(adr_index.get(num, ""), ADR_STATES)
        if file_state and idx_state and file_state != idx_state:
            warnings.append(f"ADR-{num}: estado en el archivo ({file_state}) distinto del índice ({idx_state}).")
    for num in adr_index:
        if num not in adr_files:
            errors.append(f"ADR-{num} está en el índice pero no existe el archivo.")

    # --- references --------------------------------------------------------
    undefined: dict[str, list[str]] = defaultdict(list)
    ref_count = Counter()
    for p, text in texts.items():
        if p.name == "PROJECT_FOUNDATION.md" or p.name == "0000-template.md":
            continue
        for ln, line in enumerate(text.splitlines(), 1):
            for prefix, (pattern, _) in PREFIXES.items():
                if not defined.get(prefix):
                    continue
                for m in re.finditer(pattern, line):
                    ident = m.group(0)
                    ref_count[prefix] += 1
                    if ident not in defined[prefix]:
                        undefined[ident].append(f"{rel(p)}:{ln}")
            if adr_files:
                for m in ADR_RE.finditer(line):
                    if m.group(1) not in adr_files:
                        undefined[m.group(0)].append(f"{rel(p)}:{ln}")
    for ident, locs in sorted(undefined.items()):
        more = f" (+{len(locs) - 3} más)" if len(locs) > 3 else ""
        errors.append(f"{ident} referenciado pero no definido: {', '.join(locs[:3])}{more}")

    # --- stats -------------------------------------------------------------
    open_states = OPEN_STATES
    open_by_block = Counter(
        (dec_block.get(d) or "?") for d, s in dec_state.items() if s in open_states
    )
    stats = {
        "definidos": {k: len(v) for k, v in defined.items()},
        "adr": {"archivos": len([n for n in adr_files if n != "0000"]),
                "por_estado": dict(Counter(first_state(s, ADR_STATES) or "?" for s in adr_index.values()))},
        "dec_por_estado": dict(Counter(dec_state.values())),
        "dec_abiertas_por_bloquea": dict(open_by_block),
        "referencias": dict(ref_count),
    }

    if as_json:
        print(json.dumps({"errors": errors, "warnings": warnings, "stats": stats}, ensure_ascii=False, indent=2))
    else:
        print(f"# Trazabilidad: {root}\n")
        print(f"## Errores ({len(errors)})")
        for e in errors:
            print(f"- {e}")
        print(f"\n## Avisos ({len(warnings)})")
        for w in warnings:
            print(f"- {w}")
        print("\n## Estadísticas")
        for k, v in stats.items():
            print(f"- {k}: {v}")
    return 1 if errors or (strict and warnings) else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
