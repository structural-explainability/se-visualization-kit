# SE Visualization Kit

[![PyPI](https://img.shields.io/pypi/v/se-visualization-kit?logo=pypi&label=pypi)](https://pypi.org/project/se-visualization-kit/)
[![Docs Site](https://img.shields.io/badge/docs-site-blue?logo=github)](https://structural-explainability.github.io/se-visualization-kit/)
[![Repo](https://img.shields.io/badge/repo-GitHub-black?logo=github)](https://github.com/structural-explainability/se-visualization-kit)
[![Python versions](https://img.shields.io/pypi/pyversions/se-visualization-kit?logo=python)](https://pypi.org/project/se-visualization-kit/)
[![uv managed](https://img.shields.io/badge/uv-managed-DE5FE9?logo=uv)](https://docs.astral.sh/uv/)
[![ty type checked](https://img.shields.io/badge/ty-type_checked-DE5FE9)](https://docs.astral.sh/ty/)
[![Zensical docs](https://img.shields.io/badge/Zensical-docs-blue)](https://zensical.org/)
[![License](https://img.shields.io/badge/license-Apache--2.0-blue.svg)](https://github.com/structural-explainability/se-visualization-kit/blob/main/LICENSE)

[![CI](https://github.com/structural-explainability/se-visualization-kit/actions/workflows/ci-python-zensical.yml/badge.svg?branch=main)](https://github.com/structural-explainability/se-visualization-kit/actions/workflows/ci-python-zensical.yml)
[![Docs-Deploy](https://github.com/structural-explainability/se-visualization-kit/actions/workflows/deploy-zensical.yml/badge.svg?branch=main)](https://github.com/structural-explainability/se-visualization-kit/actions/workflows/deploy-zensical.yml)
[![Release](https://github.com/structural-explainability/se-visualization-kit/actions/workflows/release-pypi.yml/badge.svg)](https://github.com/structural-explainability/se-visualization-kit/actions/workflows/release-pypi.yml)
[![Links](https://github.com/structural-explainability/se-visualization-kit/actions/workflows/links.yml/badge.svg?branch=main)](https://github.com/structural-explainability/se-visualization-kit/actions/workflows/links.yml)
[![Dependabot](https://img.shields.io/badge/Dependabot-enabled-brightgreen.svg)](https://github.com/structural-explainability/se-visualization-kit/security)

> Reusable interactive visualizations for investigating structural
> relationships, evidence, correspondence, assumptions, and change.

SE Visualization Kit is a Python toolkit in development for [Structural Explainability](https://github.com/structural-explainability).
It aims to help researchers and domain professionals explore how relationships affect outcomes without requiring expertise in the underlying mathematics.

Version [0.1.0](https://github.com/structural-explainability/se-visualization-kit/releases/tag/v0.1.0) provides command-line help and version information.
Visualizations and a public visualization API are planned.

## Command-line usage

From a local checkout, run the following commands with uv.

```shell
uv run se-visualization-kit --help
uv run se-visualization-kit --version
```

## What is an illuminator?

An illuminator is an interactive investigation built around one structural question.
The kit will provide reusable capabilities for building illuminators across domains.

For example, a software component appears in one software bill of materials (SBOM) and has no obvious match in another.
A proposed illuminator would let an investigator compare the records, follow the evidence for a possible match, and see which identifiers are missing.
An unmatched record alone does not establish that the component was removed.

## Questions the kit is intended to help investigate

- **Mathematical knowledge** - Which proof dependencies connect two results, and how do those paths differ across knowledge graphs?
- **Formal theories** - Which assumptions limit a result, and what does a computational counterexample show about its applicability?
- **Software supply chain security** - Does component identity survive a transformation, and how does the matching policy affect that assessment?
- **Prospective structural explainability** - Which changes to assumptions or constraints would alter an engineering recommendation?

## Planned views

Initial candidates include comparison, matrix, transitions, witness, boundary, and evidence inspector views.
The preferred initial format is standalone interactive HTML with accessible tables.
Static figures for publication are also anticipated.

Domain applications supply the evidence, calculations, assumptions, and scientific interpretation.
The kit will help investigators explore those materials and trace results to their sources.

---

## Authority Manifest

[.accountability/surfaces.toml](https://github.com/structural-explainability/se-visualization-kit/blob/main/.accountability/surfaces.toml)

## Changelog

[CHANGELOG.md](https://github.com/structural-explainability/se-visualization-kit/blob/main/CHANGELOG.md)

## Citation

[CITATION.cff](https://github.com/structural-explainability/se-visualization-kit/blob/main/CITATION.cff)

## Documentation

[SE Visualization Kit Documentation](https://structural-explainability.github.io/se-visualization-kit/)

## Documentation Source

[docs/en](https://github.com/structural-explainability/se-visualization-kit/tree/main/docs/en)

## License

[Apache 2.0](https://github.com/structural-explainability/se-visualization-kit/blob/main/LICENSE)

## Repository

[se-visualization-kit](https://github.com/structural-explainability/se-visualization-kit)

## Repository Manifest

[SE_MANIFEST.toml](https://github.com/structural-explainability/se-visualization-kit/blob/main/SE_MANIFEST.toml)
