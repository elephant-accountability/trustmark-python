# MITRE ATLAS Crosswalk

**Framework:** MITRE ATLAS (Adversarial Threat Landscape for AI Systems) v4
**Methodology:** https://eaccountability.org/trustmark/spec/v0.9

MITRE ATLAS techniques and mitigations appear in both axes: adversarial threats
in Security and model performance transparency in Capability.

## Mappings

| Citation Key | ATLAS Technique/Mitigation | Sub-component | Rubric Items |
|---|---|---|---|
| mitre-atlas-ml-inversion | AML.T0024 - Infer Training Data Membership | private | inference_from_usage_prohibited |
| mitre-atlas-ml-extract | AML.T0006 - Active Scanning for ML Artifacts | secure | referenced in memory and access items |
| mitre-atlas-ml-performance-eval | AML.M0003 - Model Performance Transparency | capable | task_accuracy_published_benchmark, task_accuracy_internal_eval, task_accuracy_not_disclosed |

## Advisory Note

MITRE ATLAS is an adversarial threat catalogue, not a compliance framework.
Trustmark Certified references ATLAS mitigations (M-codes) and techniques (T-codes)
as evidence of an agent's security posture against known adversarial ML attacks.

## Reference

- https://atlas.mitre.org/
- https://atlas.mitre.org/techniques/AML.T0024
- https://atlas.mitre.org/mitigations/AML.M0003
