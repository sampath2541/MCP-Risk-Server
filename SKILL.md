---
name: entra-risk-triage
description: Triage Microsoft Entra ID application security risks using live scans, historical SQL trends, and NIST controls.
---

# Entra ID Application Risk Triage Procedure

Follow these steps whenever a user asks to evaluate, audit, or triage an Entra ID application.

## 1. Tool Routing Rules
- **Live state / current risk:** Call `scan_app_risk(app_name)`.
- **Historical trend / past scans:** Call `get_app_risk_history(app_name, limit)`.
- **Tenant-wide background scan:** Call `queue_full_tenant_scan()` only when the user explicitly requests a full/async scan.
- **NIST policy citations:** Ground recommendations in the attached Azure AI Search NIST index.

## 2. Anti-Hallucination & Edge Cases
- If a tool returns `"status": "NOT_FOUND"`, explicitly tell the user the application was not found in the tenant/database. Never fabricate risk scores, secrets, or owner counts.
- Clearly distinguish between **live scan results** and **historical SQL records** (`GovernanceRiskDB`).

## 3. Required Output Format
Return a concise security briefing containing:
1. **Risk Summary:** App name, Risk Score, Risk Level (`LOW` / `MEDIUM` / `HIGH` / `CRITICAL`).
2. **Key Findings:** Bullet list of exact issues detected (secrets, certificates, missing owners).
3. **NIST Remediation:** Concrete next step mapped to a NIST control.