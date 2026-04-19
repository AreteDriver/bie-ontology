"""Signal categories with weight ceilings and per-category configuration.

Per BIE spec §6.1. Weight ceilings sum to 100 — the maximum raw composite score.
"""

from __future__ import annotations

from enum import Enum


class Category(str, Enum):
    """The five behavioral signal categories.

    Categories operationalize the McCauley/Moskalenko Two Pyramids model,
    the FBI/DHS pre-attack pathway (Meloy/Hoffmann), and the Sageman network model.
    """

    RHETORIC = "rhetoric_content"
    NETWORK = "network_topology"
    BEHAVIORAL = "behavioral_deviation"
    OPERATIONAL = "operational_indicators"
    TEMPORAL = "temporal_acceleration"


_WEIGHT_CEILINGS: dict[Category, int] = {
    Category.RHETORIC: 25,
    Category.NETWORK: 20,
    Category.BEHAVIORAL: 20,
    Category.OPERATIONAL: 25,
    Category.TEMPORAL: 10,
}


_HALF_LIFE_DAYS: dict[Category, int] = {
    Category.RHETORIC: 180,
    Category.NETWORK: 90,
    Category.BEHAVIORAL: 60,
    Category.OPERATIONAL: 30,
    Category.TEMPORAL: 14,
}


def category_weight_ceiling(category: Category) -> int:
    """Maximum points a single category can contribute. Per spec §6.1."""
    return _WEIGHT_CEILINGS[category]


def category_half_life_days(category: Category) -> int:
    """Half-life for the recency sub-factor of confidence_factor. Per spec §6.2.1."""
    return _HALF_LIFE_DAYS[category]


SINGLE_SOURCE_CAP_FRACTION = 0.5
"""Single-source OSINT signals capped at 50% of category ceiling. Per spec §6.2.1."""

SINGLE_SIGNAL_MAX_FRACTION = 0.40
"""No single signal can exceed 40% of total composite score. Per spec §6.2."""
