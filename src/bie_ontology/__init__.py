"""bie-ontology — open-core behavioral ontology and scoring engine for BIE."""

from bie_ontology.carveouts import CarveOutReason, apply_carveouts
from bie_ontology.categories import Category, category_weight_ceiling
from bie_ontology.models import (
    ConfidenceFactor,
    Entity,
    ScoreBreakdown,
    ScoreResult,
    Signal,
    Tier,
)
from bie_ontology.scoring import score_entity

__version__ = "0.1.0"

__all__ = [
    "CarveOutReason",
    "Category",
    "ConfidenceFactor",
    "Entity",
    "ScoreBreakdown",
    "ScoreResult",
    "Signal",
    "Tier",
    "apply_carveouts",
    "category_weight_ceiling",
    "score_entity",
]
