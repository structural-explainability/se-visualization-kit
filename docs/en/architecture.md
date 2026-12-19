# Architecture

## Responsibilities

Domain applications define the scientific meaning of the relationships under investigation.
They generate evidence, perform calculations, run models, choose assumptions and evaluation criteria, and supply formal proofs and scientific interpretations.

The kit is intended to present that material through accessible visual and tabular views.
Investigators should be able to select related items, compare alternatives, navigate evidence, and trace results to their sources.
Reproducible artifacts should preserve enough context to revisit the investigation from recorded evidence.

Presentation input contracts may emerge from concrete examples.
No universal scientific evidence schema has been established.

## Scientific communication

A view should distinguish source observations from assumptions and identify computed results.
It should show how a result serves as computational evidence and identify any formal proof separately.
An investigator's interpretation and any resulting recommendation should each be labeled.

For example, a comparison of software bills of materials may leave a component unmatched.
The reason matters.

| Finding | Meaning |
| --- | --- |
| Absence of evidence | The available records provide no support for a match. |
| Missing information | A field needed to assess the match is unavailable. |
| Inapplicability | The matching rule does not apply to this kind of record. |
| Bounded search result | The search found no match within its stated limits. |
| Formal impossibility | A proof rules out a match under the stated assumptions. |

## Accessibility and delivery

Intellectual accessibility starts with a recognizable question and explanations of unfamiliar terms.
Technical accessibility favors an example that opens in a browser with minimal setup.
Accessibility for people with disabilities calls for keyboard navigation, meaningful labels, and tabular alternatives that convey the same relationships as the visual view.

The preferred initial format is standalone interactive HTML.
The current direction draws on [Math Ops](https://github.com/structural-explainability/se-math-ops) and uses Python to generate HTML, CSS, JavaScript, and SVG.
Static publication-quality figures are also anticipated.
No rendering library or additional runtime dependency has been selected.
