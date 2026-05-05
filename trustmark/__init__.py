"""
trustmark — Trustmark Certified v0.9
=====================================

Open-source Python reference implementation of the Trustmark Certified standard
published by Elephant Accountability LLC.

Trustmark Certified is a Rotten-Tomatoes-style aggregate trust score for AI
agents across two independent axes:

  SECURITY  = 0.40×Secure + 0.25×Private + 0.20×Auditable + 0.15×Compliant
  CAPABILITY = 0.35×Capable + 0.25×Efficient + 0.25×Reliable + 0.15×Usable
  COMPOSITE  = 0.50×Security + 0.50×Capability

Aggregates upstream frameworks (OWASP, NIST AI RMF, ILSO 42001, SOC 2, MITRE
ATLAS) rather than inventing new criteria.

Spec  : https://eaccountability.org/trustmark/spec/v0.9  (CC BY 4.0)
Code  : https://github.com/elephant-accountability/trustmark-python  (MIT)
"""
from __future__ import annotations

from trustmark.core import (
    SubScore,
    AxisScore,
    TrustmarkResult,
    compute_trustmark,
    letter_grade,
    TRUSTMARK_VERSION,
    GRADE_TABLE,
    SECURITY_WEIGHTS,
    CAPABILITY_WEIGHTS,
)
from trustmark.rubric import score_all as load_rubric
from trustmark.frameworks import FRAMEWORK_CITATIONS, get_citation, list_frameworks
from trustmark.tiers import (
    TIERS,
    TIER_CRITERIA,
    badge_svg,
    tier_for,
    tier_label_long,
    SPEC_VERSION as TIER_SPEC_VERSION,
)

__all__ = [
    # Core dataclasses
    "SubScore",
    "AxisScore",
    "TrustmarkResult",
    # Core computation
    "compute_trustmark",
    "letter_grade",
    # Rubric entry-point
    "load_rubric",
    # Framework citations
    "FRAMEWORK_CITATIONS",
    "get_citation",
    "list_frameworks",
    # Constants
    "TRUSTMARK_VERSION",
    "GRADE_TABLE",
    "SECURITY_WEIGHTS",
    "CAPABILITY_WEIGHTS",
    # Tiers
    "TIERS",
    "TIER_CRITERIA",
    "tier_for",
    "tier_label_long",
    "badge_svg",
    "TIER_SPEC_VERSION",
]

__version__: str = "0.9.0"
__spec_version__: str = TRUSTMARK_VERSION
__author__: str = "Elephant Accountability LLC"
