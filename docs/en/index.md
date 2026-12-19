# SE Visualization Kit

Reusable interactive visualizations for investigating structural relationships, evidence, correspondence, assumptions, and change.

An **illuminator** is an interactive investigation designed to make a particular structural question understandable and explorable.
The planned kit will help researchers and domain professionals build and use illuminators without requiring expertise in the underlying mathematical formalizations.

## Example investigation

Suppose two mathematical knowledge graphs connect the same results through different intermediate steps.
An investigator might select a result, compare its proof dependencies, and follow a witness path across a boundary between two parts of the graph.
The investigator could then inspect the evidence for correspondence between steps and identify where the comparison depends on an assumption.

## Candidate views

These views are proposals.
None has been implemented.

| View | Question |
| --- | --- |
| Comparison | What is shared, different, or unmatched? |
| Matrix | Which pairs have a recorded relationship? |
| Transitions | What changed between successive states? |
| Witness | Which path or example supports a claim? |
| Boundary | Where do the stated conditions stop applying? |
| Evidence inspector | Which records, assumptions, and computations support this result? |

## Design objectives

The following are design targets for an illuminator.

- Within 30 seconds, a reader can recognize a meaningful problem.
- Within 3 minutes, an investigator can explore an example.
- Within 15 minutes, an investigator can reproduce the example from recorded evidence.

The example should also make clear what another application would need to supply to investigate a different problem.

The [architecture](architecture.md) describes the responsibilities of the kit and domain applications.
