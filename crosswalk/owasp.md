# OWASP Crosswalk

**Framework:** OWASP Top 10 for LLM Applications 2025 + OWASP Agentic AI Top 10 (2026 draft)
**Methodology:** https://eaccountability.org/trustmark/spec/v0.9

Trustmark Certified does not invent new security criteria. Every rubric item in the
Security axis maps directly to a published OWASP item below.

## OWASP Top 10 LLM Applications 2025

| Citation Key | OWASP Item | Trustmark Sub-component | Rubric Items |
|---|---|---|---|
| owasp-llm-2025-llm01 | LLM01: Prompt Injection | secure | injection_tested_published, injection_tested_internal, injection_not_tested |
| owasp-llm-2025-llm07 | LLM07: System Prompt Leakage & Insecure Authentication | secure | auth_oauth_pkce, auth_static_api_key_rotated, auth_static_api_key_no_rotation, auth_none |
| owasp-llm-2025-llm09 | LLM09: Misinformation and Improper Output Handling | secure, compliant | secret_vault_managed, secret_env_vars_no_vault, secret_hardcoded_or_unknown, vulnerability_disclosure_policy |
| owasp-llm-2025-llm02 | LLM02: Sensitive Information Disclosure | private | referenced in data minimisation items |

## OWASP Agentic AI Top 10 (2026 Draft)

| Citation Key | OWASP Item | Trustmark Sub-component | Rubric Items |
|---|---|---|---|
| owasp-agentic-2026-memory-poisoning | Agent01: Memory Poisoning | secure | memory_access_controlled, memory_access_uncontrolled |
| owasp-agentic-2026-excessive-agency | Agent02: Excessive Agency | capable | tool_use_verified, tool_use_broad |
| owasp-agentic-2026-supply-chain | Agent03: Supply Chain Compromise | secure | supply_chain_sbom_published, supply_chain_dep_scan, supply_chain_none |
| owasp-agentic-2026-orchestration | Agent04: Insecure Multi-Agent Orchestration | secure | referenced in access control items |

## Reference

- https://owasp.org/www-project-top-10-for-large-language-model-applications/
- https://owasp.org/www-project-top-10-for-agentic-ai/
