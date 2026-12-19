# SE Visualization Kit

Reusable interactive visualizations for investigating structural relationships, evidence, correspondence, assumptions, and change.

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

[MIT](https://github.com/structural-explainability/se-visualization-kit/blob/main/LICENSE)

## Repository

[se-visualization-kit](https://github.com/structural-explainability/se-visualization-kit)

## Repository Manifest

[SE_MANIFEST.toml](https://github.com/structural-explainability/se-visualization-kit/blob/main/SE_MANIFEST.toml)
