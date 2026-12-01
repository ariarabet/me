# Aria Research Toolkit

Small, inspectable Python utilities for movement and paired-response research.
Maintained by [Aria Rabet](https://github.com/ariarabet).

This is a new implementation inspired by research questions in upper-extremity
function and plantar oxygenation. It is **not the original DT-UFM or TELE-FootX
study software**, does not reproduce those studies, and has no clinical validation.
All included numeric examples are synthetic. No study participants are represented.

## Run in two minutes

Requires Python 3.10 or newer. There are no runtime dependencies.
From the repository root:

```sh
python -m researchkit angles examples/synthetic_angles.csv
python -m researchkit responses examples/synthetic_responses.csv
python -m unittest discover -s tests -v
```

Optional installation: `python -m pip install .`. The installed command is
`aria-research angles examples/synthetic_angles.csv`.

The angle example yields a 120-degree observed range, 120 degrees/second peak
absolute velocity, and 240 degrees/second signed velocity range. Those last two
endpoints are different quantities and must not be interchanged.

The response example yields three paired observations, with a mean B-minus-A
change difference of 1/3 input units. These are demonstration values, not findings.

## What works today

| Component | Input | Output |
| --- | --- | --- |
| `elbow_angle` | Shoulder, elbow, wrist coordinates | Interior angle, in degrees |
| `summarize_angles` | Seconds and interior elbow angles | Observed range and finite-difference velocity summaries |
| `paired_response` | Complete baseline/post observations in conditions A and B | Paired change summaries and sample SD |
| CSV command line | CSV files matching the examples | JSON on standard output |

See [methods and data schemas](docs/methods.md) for conventions and limitations.

## Relationship to research

Upper-extremity function motivates the angle module; plantar oxygenation
experiments motivate the paired-response module. The project currently provides
general mathematical utilities only. It contains no video pose estimator,
dual-task scoring, 29-parameter extraction, gait classifier, device integration,
exercise prescription, or validated oxygenation inference.

Original code, study results, datasets, and publication links can be added after
their provenance and permission to release are confirmed. Existing audit files in
this repository are separate documents; their presence does not validate this code.

## Contribute

Read [CONTRIBUTING.md](CONTRIBUTING.md). Useful next contributions include CSV
validation, independently checked examples, coordinate adapters, and documentation.
Each contribution must solve a real problem and pass review. See the
[development roadmap](docs/roadmap.md).

## License and provenance

New toolkit files are available under the [MIT license](LICENSE). That license
does not cover pre-existing audit reports, documents, third-party materials,
research data, or institutional software. Implementation was AI-assisted and
checked with analytic examples and automated tests; independent review is welcome.

No downloads, external contributors, clinical adoption, or program eligibility
are claimed. See the [evidence checklist](docs/eligibility.md).
