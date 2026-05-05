# Changelog

## v0.9.0 - 2026-05-05 -- Initial public release. Security + Capability axes, deterministic rubric, standards crosswalk.

### Added
- `compute_trustmark()` -- pure-math composite scoring across two axes
- `AxisScore` dataclass with per-axis letter grades
- `TrustmarkResult` dataclass with `as_dict()` and `badge_svg()` methods
- `letter_grade()` -- 7-level grading scale (A+/A/B/C/D/E/F)
- `SECURITY_RUBRIC` covering Secure (40%), Private (25%), Auditable (20%), Compliant (15%) sub-components
- `CAPABILITY_RUBRIC` covering Capable (35%), Efficient (25%), Reliable (25%), Usable (15%) sub-components
- `heuristic_check()` -- async automated public-info probe
- `FRAMEWORK_CITATIONS` -- 24 upstream framework references across OWASP, NIST AI RMF, ISO 42001, SOC 2 Type II, MITRE ATLAS
- `framework-mapping.json` -- which framework items map to which sub-components
- `public-leaderboard-seed.json` -- 9 public agents with null placeholder scores
- Typer CLI: `trustmark grade`, `trustmark show`, `trustmark frameworks list`, `trustmark frameworks show`
- Full test suite: 100+ tests, all passing
- AcmeBot worked example (spec reference implementation)
- Rotten-Tomatoes-style SVG badge via `TrustmarkResult.badge_svg()`
- Crosswalk documents for OWASP, NIST AI RMF, ISO 42001, SOC 2, MITRE ATLAS

### Spec Compliance
- Trustmark Certified v0.9 RFC
- Security axis: 0.40xSecure + 0.25xPrivate + 0.20xAuditable + 0.15xCompliant
- Capability axis: 0.35xCapable + 0.25xEfficient + 0.25xReliable + 0.15xUsable
- Composite: 0.50xSecurity + 0.50xCapability
- Grade thresholds: 95-100 A+, 85-94 A, 70-84 B, 55-69 C, 40-54 D, 25-39 E, 0-24 F
