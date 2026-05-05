# SOC 2 Crosswalk

**Framework:** SOC 2 Type II (AICPA Trust Services Criteria)
**Methodology:** https://eaccountability.org/trustmark/spec/v0.9

SOC 2 Type II Trust Services Criteria (TSC) appear across Security axis sub-components.

## Mappings

| Citation Key | TSC Item | Sub-component | Rubric Items |
|---|---|---|---|
| soc2-cc1-1 | CC1.1 - Control Environment | compliant | soc2_type2_attested, soc2_type1_attested, soc2_in_progress |
| soc2-cc6-1 | CC6.1 - Logical Access Security | secure | referenced in access control items |
| soc2-cc6-7 | CC6.7 - Data Transmission Controls | private | data_residency_specified, third_party_subprocessors_listed |
| soc2-cc7-2 | CC7.2 - Monitoring Infrastructure | auditable | audit_log_immutable, audit_log_mutable, audit_log_none |
| soc2-a1-1 | A1.1 - Availability Commitments | reliable | uptime_sla_99_9, uptime_sla_99, uptime_sla_none |
| soc2-a1-2 | A1.2 - Capacity Monitoring | reliable | error_rate_disclosed |

## Type I vs. Type II

Trustmark awards more points for SOC 2 Type II (35 pts) than Type I (15 pts) because
Type II covers operating effectiveness over a defined period, not just design.

## Reference

- https://www.aicpa.org/resources/article/soc-2-reporting-on-an-examination-of-controls-at-a-service-organization
