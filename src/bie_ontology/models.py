"""Pydantic models for entities, signals, and scoring outputs.

Every output model is designed to be serialized into the explainability payload
documented in BIE spec §8 — every score must be reproducible from these fields.
"""

from __future__ import annotations

from datetime import datetime, timezone
from enum import Enum
from typing import Annotated

from pydantic import BaseModel, Field, NonNegativeFloat, NonNegativeInt

from bie_ontology.categories import Category


class Tier(str, Enum):
    """Risk tiers per BIE spec §6.3. No automated action at any tier."""

    BASELINE = "BASELINE"      # 0–20
    MONITOR = "MONITOR"        # 21–40
    ELEVATED = "ELEVATED"      # 41–60
    HIGH = "HIGH"              # 61–80
    CRITICAL = "CRITICAL"      # 81–100


def tier_for_score(score: float) -> Tier:
    """Map composite score to risk tier. Per spec §6.3."""
    if score <= 20:
        return Tier.BASELINE
    if score <= 40:
        return Tier.MONITOR
    if score <= 60:
        return Tier.ELEVATED
    if score <= 80:
        return Tier.HIGH
    return Tier.CRITICAL


class Entity(BaseModel):
    """An assessed entity. Demographic fields are intentionally absent —
    they are stripped at the ingestion pipeline before reaching this model."""

    id: str
    jurisdiction: str = Field(
        description="ISO-3166-2 region code, e.g. 'US-CA'. Drives the §9.6 matrix."
    )
    role_baseline: dict[str, float] | None = Field(
        default=None,
        description="Optional role-based behavioral baseline for deviation scoring.",
    )


class Signal(BaseModel):
    """A single behavioral signal contributing to the score.

    Signal records carry the data needed to recompute confidence_factor and to
    explain the contribution. Signals that are filtered by carve-outs are still
    instantiated but routed through `apply_carveouts` before scoring.
    """

    category: Category
    kind: str = Field(description="Signal subtype identifier, e.g. 'mass_download'.")
    magnitude: NonNegativeFloat = Field(
        description="Raw magnitude before weight + confidence; 0–category_ceiling."
    )
    source_count: NonNegativeInt = Field(
        default=1,
        description="Number of independent sources corroborating this signal.",
    )
    age_days: NonNegativeFloat = Field(
        default=0.0,
        description="Age of signal in days; drives recency sub-factor.",
    )
    is_single_source_osint: bool = Field(
        default=False,
        description="If True, single-source OSINT cap applies. Per spec §6.2.1.",
    )
    detected_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))


class ConfidenceFactor(BaseModel):
    """Decomposition of the confidence_factor scalar. Per spec §6.2.1."""

    source_quality: Annotated[float, Field(ge=0.0, le=1.0)]
    recency: Annotated[float, Field(ge=0.0, le=1.0)]
    corroboration: Annotated[float, Field(ge=0.0, le=1.0)]
    composite: Annotated[float, Field(ge=0.1, le=1.0)]


class SignalContribution(BaseModel):
    """How a single signal contributed to the final score. Audit-ready."""

    signal: Signal
    raw_score: float
    confidence_factor: ConfidenceFactor
    weighted_contribution: float
    capped: bool = Field(
        default=False,
        description="True if weighted_contribution was reduced by single-source cap.",
    )


class ScoreBreakdown(BaseModel):
    """Per-category breakdown for the explainability payload."""

    category: Category
    score: float
    ceiling: int
    contributions: list[SignalContribution]


class ExcludedSignal(BaseModel):
    """A signal that was filtered out by a carve-out. Always logged."""

    signal: Signal
    reason: str


class ScoreResult(BaseModel):
    """Top-level output of `score_entity`. Mirrors BIE spec §8 explainability JSON."""

    entity_id: str
    composite_score: float
    tier: Tier
    breakdown: list[ScoreBreakdown]
    excluded_carveouts: list[ExcludedSignal]
    confidence: float = Field(
        description="Mean confidence_factor across contributing signals; 0–1."
    )
    rubric_version: str
    generated_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
