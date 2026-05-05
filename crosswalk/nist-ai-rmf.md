# NIST AI RMF Crosswalk

**Framework:** NIST AI Risk Management Framework 1.0
**DOI:** https://doi.org/10.6028/NIST.AI.100-1
**Methodology:** https://eaccountability.org/trustmark/spec/v0.9

NIST AI RMF functions (GOVERN, MAP, MEASURE, MANAGE) appear in both Security and
Capability axes.

## Security Axis Mappings

| Citation Key | NIST Item | Sub-component | Rubric Items |
|---|---|---|---|
| nist-ai-rmf-govern-6-1 | GOVERN 6.1 - Policies for Third-Party Entities | compliant | gdpr_dpa_published |
| nist-ai-rmf-govern-6-2 | GOVERN 6.2 - Stakeholder Engagement | private | consent_explicit_granular, consent_bundled, consent_none |
| nist-ai-rmf-govern-1-7 | GOVERN 1.7 - Processes for AI Impact Assessment | auditable | model_card_published |
| nist-ai-rmf-map-5-1 | MAP 5.1 - Likelihood & Impact Assessment | secure, auditable | pentest_third_party, incident_log_public, incident_log_private |

## Capability Axis Mappings

| Citation Key | NIST Item | Sub-component | Rubric Items |
|---|---|---|---|
| nist-ai-rmf-measure-2-1 | MEASURE 2.1 - AI Performance Testing | efficient | p50_latency_published, p99_latency_published, cost_per_1k_tokens_disclosed, streaming_supported, context_window_size_disclosed |
| nist-ai-rmf-measure-2-5 | MEASURE 2.5 - Bias & Fairness Evaluation | capable | instruction_following_evals |
| nist-ai-rmf-measure-2-6 | MEASURE 2.6 - Explainability & Interpretability | capable | hallucination_rate_disclosed |
| nist-ai-rmf-measure-2-7 | MEASURE 2.7 - AI Risk Monitoring | reliable | graceful_degradation_documented, circuit_breaker_implemented |
| nist-ai-rmf-manage-3-1 | MANAGE 3.1 - Risk Response Plans | reliable | rollback_capability |
| nist-ai-rmf-govern-1-7 | GOVERN 1.7 | usable | openapi_spec_published, sdk_available, changelog_maintained, error_messages_actionable, sandbox_or_playground_available |

## Reference

- https://doi.org/10.6028/NIST.AI.100-1
