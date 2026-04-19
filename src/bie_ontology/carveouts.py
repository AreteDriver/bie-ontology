"""Statutory and ethical carve-outs. Filter signals BEFORE scoring.

Per BIE spec §6.1 + §9.1. Carve-outs are non-negotiable: removing them in
derivative works may violate federal labor law (NLRA §7, SOX, FMLA, ADA, USERRA)
and state civil rights law. See NOTICE.

Carve-out enforcement is logged. An analyst cannot override; only a compliance role
can audit the exclusion log.
"""

from __future__ import annotations

from enum import Enum

from bie_ontology.categories import Category
from bie_ontology.models import ExcludedSignal, Signal


class CarveOutReason(str, Enum):
    """Reasons a signal may be filtered before scoring."""

    NLRA_SECTION_7 = "nlra_section_7_concerted_activity"
    WHISTLEBLOWER = "whistleblower_protected_report"
    FMLA_LEAVE = "fmla_protected_leave"
    ADA_ACCOMMODATION = "ada_protected_accommodation"
    RELIGIOUS_OBSERVANCE = "religious_protected_observance"
    USERRA_MILITARY = "userra_protected_military_leave"
    JURY_DUTY = "jury_duty_protected"
    VOTING_TIME = "voting_time_protected"
    OFF_DUTY_LAWFUL_CONDUCT = "off_duty_lawful_conduct_protected"
    BIPA_BIOMETRIC = "bipa_biometric_excluded"
    DEMOGRAPHIC_PROXY = "demographic_proxy_filtered"


_CONCERTED_ACTIVITY_KINDS = frozenset({
    "wage_discussion",
    "working_conditions_complaint",
    "union_activity",
    "collective_grievance",
    "concerted_complaint",
})

_WHISTLEBLOWER_KINDS = frozenset({
    "sox_protected_report",
    "dodd_frank_protected_report",
    "state_whistleblower_report",
    "regulatory_complaint",
})

_PROTECTED_ABSENCE_KINDS = frozenset({
    "fmla_leave",
    "ada_accommodation",
    "religious_observance",
    "military_leave",
    "userra_leave",
    "jury_duty",
    "voting_time",
})

_BIOMETRIC_KINDS = frozenset({
    "facial_recognition",
    "gait_analysis",
    "voice_print",
    "keystroke_biometric",
    "iris_scan",
})

_OFF_DUTY_KINDS = frozenset({
    "personal_social_media",
    "personal_device_activity",
    "off_duty_location",
    "personal_account_activity",
})


def _classify(signal: Signal) -> CarveOutReason | None:
    """Return the carve-out reason that applies to this signal, or None.

    Carve-out logic operates on the signal `kind` field plus category context.
    Real ingestion pipelines would also consult HR-system classification of
    protected absences before constructing the Signal at all.
    """
    kind = signal.kind.lower()

    if signal.category is Category.RHETORIC:
        if kind in _CONCERTED_ACTIVITY_KINDS:
            return CarveOutReason.NLRA_SECTION_7
        if kind in _WHISTLEBLOWER_KINDS:
            return CarveOutReason.WHISTLEBLOWER

    if signal.category is Category.BEHAVIORAL:
        if kind in _PROTECTED_ABSENCE_KINDS:
            mapping = {
                "fmla_leave": CarveOutReason.FMLA_LEAVE,
                "ada_accommodation": CarveOutReason.ADA_ACCOMMODATION,
                "religious_observance": CarveOutReason.RELIGIOUS_OBSERVANCE,
                "military_leave": CarveOutReason.USERRA_MILITARY,
                "userra_leave": CarveOutReason.USERRA_MILITARY,
                "jury_duty": CarveOutReason.JURY_DUTY,
                "voting_time": CarveOutReason.VOTING_TIME,
            }
            return mapping[kind]
        if kind in _BIOMETRIC_KINDS:
            return CarveOutReason.BIPA_BIOMETRIC
        if kind in _OFF_DUTY_KINDS:
            return CarveOutReason.OFF_DUTY_LAWFUL_CONDUCT

    return None


def apply_carveouts(signals: list[Signal]) -> tuple[list[Signal], list[ExcludedSignal]]:
    """Filter signals through carve-out rules.

    Returns (signals_to_score, signals_excluded). Excluded signals are NOT
    discarded — they are returned with reason for audit logging.
    """
    kept: list[Signal] = []
    excluded: list[ExcludedSignal] = []
    for signal in signals:
        reason = _classify(signal)
        if reason is None:
            kept.append(signal)
        else:
            excluded.append(ExcludedSignal(signal=signal, reason=reason.value))
    return kept, excluded
