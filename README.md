# EVE™ Public Research

**Check declared evidence origins and detect contradictory claims with two standalone Python experiments.**

An independent experimental research initiative by Diamond Project, France.

## Quick start

Requires Git and Python 3. No packages, credentials or API calls.

```sh
git clone https://github.com/Bergerlvd/EVE-Public-Research.git
cd EVE-Public-Research
python demonstrators/source_origins.py
python demonstrators/contradictions.py
```

The first script counts distinct declared origins rather than repeated reports. The second classifies synthetic Boolean claims as insufficient, contested, requiring review, or corroborated according to declared labels.

Both use ASCII origin identifiers, ignoring surrounding spaces and tabs and normalizing case. Missing origins are not independent evidence. Distinct labels do not prove actual independence or factual truth.

[Demonstrator documentation](demonstrators/README.md) · [Contradiction experiment](demonstrators/CONTRADICTIONS.md) · [Historical results](demonstrators/RESULTS.md)

EVE investigates evidence-based AI orchestration, systems qualification, reproducibility and human-governed execution. This repository is a public research interface, not the implementation of the private EVE platform.

## Research priorities
- Evidence provenance and independent corroboration
- Evaluation, error detection and regression testing
- Human authorization and accountability
- Real-world dependency modelling

## Research status
Experimental. No claim of production readiness, independent certification, or superiority over other AI systems is made. Results will be published with scope, methods and limitations when verified and cleared for disclosure.

## Collaboration
Researchers and engineers are welcome to raise methodological questions and propose independent evaluations through GitHub Issues. Please do not submit confidential or personal data.

## Français
EVE est une initiative expérimentale de Diamond Project consacrée à l’orchestration de l’IA, à la qualification des systèmes et à la gouvernance humaine. Cet espace public présente les travaux autorisés à la diffusion, sans divulguer les architectures propriétaires.

[Diamond Project](https://diamondproject.gold)

## Open Problem Lab

[Propose a research or engineering challenge](https://github.com/Bergerlvd/EVE-Public-Research/issues/new?template=problem.yml) · [Collaboration protocol](OPEN_PROBLEM_LAB.md). Public, non-confidential submissions only. Acceptance is subject to review.

## Public launch and professional collaboration

[Founding announcement](ANNOUNCEMENT.md) · [Free access and professional services](SERVICES.md)

## Strategic partnerships

[Independent mandate-based partnerships](PARTNERSHIPS.md) for organizations and institutions.

If these experiments are useful to you, consider starring the repository.
