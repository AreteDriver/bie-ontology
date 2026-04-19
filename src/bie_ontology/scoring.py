"""Composite scoring engine. Per BIE spec §6.2 and §6.2.1.

Scoring is fully deterministic from inputs + rubric version. There is no hidden
state. Every contribution can be recomputed and explained.
"""

from __future__ import annotations

import math
from collections import defaultdict

from bie_ontology.carveouts import apply_carveouts
from bie_ontology.categories import (
    SINGLE_SIGNAL_MAX_FRACTION,
    SINGLE_SOURCE_CAP_FRACTION,
    Category,
    category_half_life_days,
    category_weight_ceiling,
)
from bie_ontology.models import (
    ConfidenceFactor,
    Entity,
    ScoreBreakdown,
    ScoreResult,
    Signal,
    SignalContribution,
    tier_for_score,
)

RUBRIC_VERSION = "bie-ontology-0.1.0"


def _source_quality(signal: Signal) -> float:
    """Sub-factor: vetted vs OSINT-multi vs OSINT-single vs analyst-attested."""
    if signal.is_single_source_osint:
        return 0.3
    if signal.source_count >= 3:
        return 0.8
    if signal.source_count == 2:
        return 0.6
    return 1.0  # vetted/structured signal with single source


def _recency(signal: Signal) -> float:
    """Sub-factor: exp(-age/half_life) per category."""
    half_life = category_half_life_days(signal.category)
    return math.exp(-signal.age_days / half_life)


def _corroboration(signal: Signal) -> float:
    """Sub-factor: 1 - 0.5 * exp(-(n-1)). Diminishing returns past ~4 sources."""
    n = max(signal.source_count, 1)
    return 1.0 - 0.5 * math.exp(-(n - 1))


def _confidence_factor(signal: Signal) -> ConfidenceFactor:
    sq = _source_quality(signal)
    rec = _recency(signal)
    corr = _corroboration(signal)
    composite = max(sq * rec * corr, 0.1)  # floor to prevent zero in normalization
    return ConfidenceFactor(
        source_quality=sq, recency=rec, corroboration=corr, composite=composite
    )


def _score_signal(signal: Signal) -> tuple[SignalContribution, float]:
    """Compute one signal's contribution. Returns (contribution_record, weighted_value)."""
    cf = _confidence_factor(signal)
    raw = float(signal.magnitude)
    weighted = raw * cf.composite

    ceiling = category_weight_ceiling(signal.category)
    capped = False
    if signal.is_single_source_osint:
        cap = ceiling * SINGLE_SOURCE_CAP_FRACTION
        if weighted > cap:
            weighted = cap
            capped = True

    return (
        SignalContribution(
            signal=signal,
            raw_score=raw,
            confidence_factor=cf,
            weighted_contribution=weighted,
            capped=capped,
        ),
        weighted,
    )


def _enforce_single_signal_cap(
    contributions: list[SignalContribution], total: float
) -> tuple[list[SignalContribution], float]:
    """No single signal exceeds 40% of POST-CAP total. Per spec §6.2.

    The cap exists to prevent single-variable profiling — it requires multiple
    signals to be meaningful. With only one contributing signal there is nothing
    to balance against, so the cap is skipped (the single signal IS the score).
    With multiple signals, capping reduces total, which lowers the cap; iterate
    to fixpoint.
    """
    nonzero = [c for c in contributions if c.weighted_contribution > 0]
    if len(nonzero) <= 1 or total <= 0:
        return contributions, total
    epsilon = 1e-6
    for _ in range(50):  # bounded iteration; converges in <10 in practice
        cap = total * SINGLE_SIGNAL_MAX_FRACTION
        max_c = max(contributions, key=lambda c: c.weighted_contribution)
        if max_c.weighted_contribution <= cap + epsilon:
            break
        reduction = max_c.weighted_contribution - cap
        max_c.weighted_contribution = cap
        max_c.capped = True
        total -= reduction
    return contributions, total


def score_entity(entity: Entity, signals: list[Signal]) -> ScoreResult:
    """Compute composite risk score for an entity.

    Process:
      1. Apply carve-outs (§6.1, §9.1) — exclude protected signals BEFORE scoring
      2. Compute confidence_factor + weighted contribution per signal (§6.2.1)
      3. Cap each category at its ceiling (§6.1)
      4. Enforce single-signal 40% cap (§6.2)
      5. Sum to composite; map to tier (§6.3)

    Every step is reproducible from the rubric version.
    """
    kept, excluded = apply_carveouts(signals)

    by_category: dict[Category, list[SignalContribution]] = defaultdict(list)
    for sig in kept:
        contribution, _ = _score_signal(sig)
        by_category[sig.category].append(contribution)

    breakdowns: list[ScoreBreakdown] = []
    composite = 0.0
    confidence_values: list[float] = []
    for category in Category:
        contributions = by_category.get(category, [])
        category_total = sum(c.weighted_contribution for c in contributions)
        ceiling = category_weight_ceiling(category)
        if category_total > ceiling:
            scale = ceiling / category_total
            for c in contributions:
                c.weighted_contribution *= scale
            category_total = ceiling
        breakdowns.append(
            ScoreBreakdown(
                category=category,
                score=round(category_total, 2),
                ceiling=ceiling,
                contributions=contributions,
            )
        )
        composite += category_total
        confidence_values.extend(c.confidence_factor.composite for c in contributions)

    all_contributions = [c for b in breakdowns for c in b.contributions]
    all_contributions, composite = _enforce_single_signal_cap(all_contributions, composite)

    composite = max(0.0, min(100.0, composite))
    avg_confidence = (
        round(sum(confidence_values) / len(confidence_values), 3)
        if confidence_values
        else 0.0
    )

    return ScoreResult(
        entity_id=entity.id,
        composite_score=round(composite, 2),
        tier=tier_for_score(composite),
        breakdown=breakdowns,
        excluded_carveouts=excluded,
        confidence=avg_confidence,
        rubric_version=RUBRIC_VERSION,
    )
