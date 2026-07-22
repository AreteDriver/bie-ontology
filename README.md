# bie-ontology

**The open-core scoring engine and behavioral ontology for the Behavioral Intel Engine (BIE).**

`bie-ontology` is the auditable, citable rubric and scoring kernel for [BIE](https://github.com/AreteDriver) — an insider risk platform built on the principle that every score must be defensible in court. This package contains the parts that should be open: the ontology, the scoring math, the carve-outs that protect labor and civil-liberties, and the explainability primitives. Infrastructure, multitenancy, integrations, and operational tooling remain proprietary in the commercial BIE product.

## Why open

Insider-risk scoring systems make decisions that get people fired, sued, and investigated. Opaque rubrics hidden behind enterprise NDAs are a structural liability for the people being scored, the analysts using the system, and the customers buying it. We open the rubric so:

- **Customers' counsel** can review the scoring logic before deployment.
- **Auditors** (NYC Local Law 144, EEOC, internal compliance) can verify what the rubric does without subpoenas.
- **Academics and civil-liberties researchers** can challenge the methodology in the open.
- **Employees being assessed** have a path to understand how decisions about them are made.

This is open-core, not open-source-everything. We keep distribution, multitenancy, BYOK, and integrations proprietary because that's what the commercial product sells. The rubric stays open because the rubric is what *should* be inspectable.

## What's in here

- **Behavioral ontology** — the Two Pyramids model (McCauley/Moskalenko), FBI/DHS pre-attack pathway (Meloy/Hoffmann), Sageman network model, operationalized as scoring categories.
- **Composite scoring engine** — the math from BIE spec §6.2, including the `confidence_factor` decomposition.
- **Carve-out filters** — NLRA §7 (concerted activity), whistleblower (SOX/Dodd-Frank), protected absences (FMLA, ADA, religious, military, jury, voting). Enforced at signal ingestion, audit-logged, analyst-non-overridable.
- **Explainability primitives** — every score returns a citation chain to the rubric and a per-category breakdown.

## What's *not* in here

- Multi-tenant isolation, SSO, BYOK, customer SOC integrations, DSAR endpoints — proprietary to commercial BIE.
- The validation corpus + calibration data — sensitive; available to customers under NDA.
- Production-hardened ingestion pipelines, audit ledger implementation, dashboard UIs.

## Install

```bash
pip install bie-ontology
```

## Usage

```python
from bie_ontology import Entity, Signal, score_entity
from bie_ontology.categories import Category

entity = Entity(id="E-001", jurisdiction="US-CA")
signals = [
    Signal(category=Category.OPERATIONAL, kind="mass_download",
           magnitude=18, source_count=3, age_days=2),
    Signal(category=Category.BEHAVIORAL, kind="off_hours_burst",
           magnitude=10, source_count=2, age_days=5),
]

result = score_entity(entity, signals)
print(result.composite_score)   # 0–100
print(result.tier)              # BASELINE | MONITOR | ELEVATED | HIGH | CRITICAL
print(result.breakdown)         # per-category scores + signal trace
print(result.excluded_carveouts)  # signals filtered by NLRA/protected-absence rules
```

Every score is reproducible from its inputs and the published rubric version. There is no hidden state.

## Carve-outs (read this if you do anything with this library)

The following signal categories are *never* counted toward an entity's score:

- **Wage discussion, working-conditions complaints, union activity, concerted activity** — protected by NLRA §7. Filtered at the rhetoric layer.
- **Whistleblower reports** — protected under SOX, Dodd-Frank, and state statutes. Routed away from scoring entirely.
- **FMLA leave, ADA accommodations, religious observance, military leave (USERRA), jury duty, voting time** — protected absences. Excluded from behavioral-deviation scoring.
- **Off-duty lawful conduct** — protected in CA, CO, NY (and others). Personal social media, personal devices, personal accounts are not ingested.
- **Race, religion, ethnicity, national origin, biometric identifiers (BIPA-state employees)** — never inputs.

If you fork this rubric and remove these carve-outs, you are no longer using `bie-ontology` — you are using a derivative work that may violate federal labor law and state civil rights law. We require carve-outs to remain enforced in any redistribution; see LICENSE.

## License

Apache License 2.0. See [LICENSE](LICENSE).

The Apache 2.0 patent grant matters for enterprise adoption. The license also requires that any derivative work preserve the carve-out enforcement — see NOTICE.

## Companion documents

- BIE Architecture Spec — full system design (private, available to customers under NDA)
- Threat Model — three-persona walkthrough (private)
- Customer & Legal Regime — corporate B2B SaaS positioning (private)
- Market Analysis — vertical strategy, pricing, pilot ICP (private)

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). PRs that weaken or remove carve-outs will be rejected. PRs that strengthen explainability, add citations to the rubric, or expand carve-outs to new jurisdictions are welcomed.

## Status

Pre-release. API may change. Production use should pin to a specific version. Last verified 2026-07-22.

## Maintainer

ARETE / AreteDriver — github.com/AreteDriver
