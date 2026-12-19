# DECISIONS

<!-- markdownlint-disable MD024 -->

Architectural decisions for `se-visualization-kit`.

This document records current load-bearing decisions, rationale, and consequences.

---

## VK-D-0001: Domain applications own scientific meaning

### Date recorded

2026-12-19

### Decision

SE Visualization Kit provides a shared presentation layer for interactive investigations.
Domain applications retain ownership of definitions, calculations, evidence, assumptions, evaluation criteria, proofs, and interpretations.

### Rationale

Different disciplines can share ways to compare structures and explore evidence while assigning different meanings to the relationships they study.

### Consequences

Views must distinguish observations, assumptions, computed results, computational evidence, formal proofs, interpretations, and recommendations.
Presentation input contracts remain open until concrete examples establish what the views need.
The kit defines no universal scientific evidence schema.

---

## VK-D-0002: Prefer standalone interactive HTML for initial investigations

### Date recorded

2026-12-19

### Decision

The preferred starting point is Python-generated HTML, CSS, JavaScript, and SVG.
Static figures remain a prospective publication format.

### Rationale

A browser-readable artifact can give a domain professional a direct way to investigate an example and revisit the evidence behind it.

### Consequences

Designs should include accessible tabular alternatives and preserve provenance for reproduction.
No rendering library has been selected.

---

## VK-D-0003: Retain the shared Python workflow

### Date recorded

2026-12-19

### Decision

The project retains Python 3.15, uv, Hatchling, Hatch VCS, and the configured quality checks.
Zensical and mkdocstrings remain the documentation tools.

### Rationale

The shared workflow keeps development, packaging, and documentation consistent with other SE Python projects.

### Consequences

The package starts without runtime dependencies.
Future API documentation will draw on source docstrings when public interfaces exist.

<!-- markdownlint-enable MD024 -->
