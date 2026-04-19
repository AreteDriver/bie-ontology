"""Behavioral tests for the scoring engine. These should be readable by counsel."""

from __future__ import annotations

import pytest

from bie_ontology import (
    Category,
    Entity,
    Signal,
    Tier,
    score_entity,
)
from bie_ontology.carveouts import CarveOutReason


@pytest.fixture
def entity() -> Entity:
    return Entity(id="E-TEST-001", jurisdiction="US-CA")


def test_empty_signals_yields_baseline(entity: Entity) -> None:
    result = score_entity(entity, [])
    assert result.composite_score == 0.0
    assert result.tier is Tier.BASELINE
    assert result.confidence == 0.0


def test_single_operational_signal_scores(entity: Entity) -> None:
    signals = [
        Signal(
            category=Category.OPERATIONAL,
            kind="mass_download",
            magnitude=20,
            source_count=3,
            age_days=1,
        )
    ]
    result = score_entity(entity, signals)
    assert result.composite_score > 0
    assert result.tier in {Tier.BASELINE, Tier.MONITOR}
    assert any(b.category is Category.OPERATIONAL for b in result.breakdown)


def test_category_ceiling_enforced(entity: Entity) -> None:
    """Three large operational signals should not exceed the 25-pt ceiling."""
    signals = [
        Signal(
            category=Category.OPERATIONAL,
            kind=f"download_burst_{i}",
            magnitude=20,
            source_count=3,
            age_days=0,
        )
        for i in range(3)
    ]
    result = score_entity(entity, signals)
    operational = next(b for b in result.breakdown if b.category is Category.OPERATIONAL)
    assert operational.score <= 25.0


def test_single_signal_40_percent_cap(entity: Entity) -> None:
    """No single signal contributes more than 40% of total composite."""
    signals = [
        Signal(
            category=Category.OPERATIONAL,
            kind="huge_signal",
            magnitude=25,
            source_count=3,
            age_days=0,
        ),
        Signal(
            category=Category.BEHAVIORAL,
            kind="small_signal",
            magnitude=2,
            source_count=2,
            age_days=0,
        ),
    ]
    result = score_entity(entity, signals)
    if result.composite_score > 0:
        cap = result.composite_score * 0.40
        for breakdown in result.breakdown:
            for contribution in breakdown.contributions:
                assert contribution.weighted_contribution <= cap + 0.01


def test_nlra_section_7_carveout(entity: Entity) -> None:
    """Wage discussion is concerted activity. Must NOT score."""
    signals = [
        Signal(
            category=Category.RHETORIC,
            kind="wage_discussion",
            magnitude=25,
            source_count=3,
            age_days=0,
        )
    ]
    result = score_entity(entity, signals)
    assert result.composite_score == 0.0
    assert len(result.excluded_carveouts) == 1
    assert result.excluded_carveouts[0].reason == CarveOutReason.NLRA_SECTION_7.value


def test_whistleblower_carveout(entity: Entity) -> None:
    """SOX-protected reports must NOT score."""
    signals = [
        Signal(
            category=Category.RHETORIC,
            kind="sox_protected_report",
            magnitude=25,
            source_count=3,
            age_days=0,
        )
    ]
    result = score_entity(entity, signals)
    assert result.composite_score == 0.0
    assert any(
        e.reason == CarveOutReason.WHISTLEBLOWER.value
        for e in result.excluded_carveouts
    )


def test_protected_absence_carveout(entity: Entity) -> None:
    """FMLA leave must NOT contribute to behavioral deviation."""
    signals = [
        Signal(
            category=Category.BEHAVIORAL,
            kind="fmla_leave",
            magnitude=20,
            source_count=1,
            age_days=0,
        )
    ]
    result = score_entity(entity, signals)
    assert result.composite_score == 0.0
    assert any(
        e.reason == CarveOutReason.FMLA_LEAVE.value for e in result.excluded_carveouts
    )


def test_biometric_signal_excluded(entity: Entity) -> None:
    """Biometric signals are out of scope (BIPA exposure) for v1."""
    signals = [
        Signal(
            category=Category.BEHAVIORAL,
            kind="facial_recognition",
            magnitude=15,
            source_count=2,
            age_days=0,
        )
    ]
    result = score_entity(entity, signals)
    assert any(
        e.reason == CarveOutReason.BIPA_BIOMETRIC.value
        for e in result.excluded_carveouts
    )


def test_off_duty_signal_excluded(entity: Entity) -> None:
    """Personal social media activity is off-duty conduct — excluded."""
    signals = [
        Signal(
            category=Category.BEHAVIORAL,
            kind="personal_social_media",
            magnitude=15,
            source_count=2,
            age_days=0,
        )
    ]
    result = score_entity(entity, signals)
    assert any(
        e.reason == CarveOutReason.OFF_DUTY_LAWFUL_CONDUCT.value
        for e in result.excluded_carveouts
    )


def test_single_source_osint_capped(entity: Entity) -> None:
    """Single-source OSINT signals are capped at 50% of category ceiling."""
    signals = [
        Signal(
            category=Category.OPERATIONAL,
            kind="osint_observation",
            magnitude=25,
            source_count=1,
            age_days=0,
            is_single_source_osint=True,
        )
    ]
    result = score_entity(entity, signals)
    operational = next(b for b in result.breakdown if b.category is Category.OPERATIONAL)
    # Ceiling = 25, cap = 12.5
    assert operational.score <= 12.5 + 0.01


def test_recency_decay_reduces_old_signals(entity: Entity) -> None:
    """An old behavioral signal should score lower than a fresh one."""
    fresh = Signal(
        category=Category.BEHAVIORAL,
        kind="off_hours_burst",
        magnitude=15,
        source_count=3,
        age_days=0,
    )
    old = Signal(
        category=Category.BEHAVIORAL,
        kind="off_hours_burst",
        magnitude=15,
        source_count=3,
        age_days=180,  # 3 half-lives for behavioral
    )
    fresh_result = score_entity(entity, [fresh])
    old_result = score_entity(entity, [old])
    assert fresh_result.composite_score > old_result.composite_score


def test_tier_thresholds() -> None:
    from bie_ontology.models import tier_for_score

    assert tier_for_score(0) is Tier.BASELINE
    assert tier_for_score(20) is Tier.BASELINE
    assert tier_for_score(21) is Tier.MONITOR
    assert tier_for_score(40) is Tier.MONITOR
    assert tier_for_score(41) is Tier.ELEVATED
    assert tier_for_score(60) is Tier.ELEVATED
    assert tier_for_score(61) is Tier.HIGH
    assert tier_for_score(80) is Tier.HIGH
    assert tier_for_score(81) is Tier.CRITICAL
    assert tier_for_score(100) is Tier.CRITICAL


def test_explainability_payload_complete(entity: Entity) -> None:
    """Result must include all fields needed for the §8 explainability JSON."""
    signals = [
        Signal(
            category=Category.OPERATIONAL,
            kind="mass_download",
            magnitude=18,
            source_count=3,
            age_days=2,
        )
    ]
    result = score_entity(entity, signals)
    assert result.entity_id == "E-TEST-001"
    assert result.rubric_version.startswith("bie-ontology-")
    assert result.confidence > 0
    assert result.tier is not None
    assert all(b.ceiling > 0 for b in result.breakdown)
    operational = next(b for b in result.breakdown if b.category is Category.OPERATIONAL)
    assert len(operational.contributions) == 1
    contribution = operational.contributions[0]
    assert contribution.confidence_factor.composite > 0
    assert contribution.signal.kind == "mass_download"
