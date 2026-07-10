---
status: Draft
owner: "Tech Lead"
reviewers: ["Finance Ops PM", "Security Lead"]
updated_at: "2026-07-10"
feature_size: "M"
target_surfaces: ["backend-service"]
---

# SAD - invoice-approval-guardrails

## 1. Purpose

Add backend guardrails around flagged invoice release decisions while leaving accounting and vendor
compliance systems as existing sources of truth.

## 6. Runtime view

### Release flagged invoice

```mermaid
sequenceDiagram
  participant Approver as Finance Approver
  participant Service as Invoice Service
  participant Compliance as Vendor Compliance
  participant Audit as Audit Log
  Approver->>Service: request release decision
  Service->>Compliance: check current vendor hold state
  alt vendor clear and approver authorized
    Service->>Audit: record release decision
    Service-->>Approver: show invoice cleared
  else vendor held or actor unauthorized
    Service->>Audit: record denied release attempt
    Service-->>Approver: show blocked reason
  end
```

## 11. Risks / technical debt

| ID | Risk / debt | Severity | Status | Handling |
|---|---|---|---|---|
| SAD-R1 | Approval workflow and vendor compliance can disagree during release | High | Open | release path must re-check latest compliance state before clearing payment processing |
| SAD-R2 | Audit events are eventually consistent | Medium | Accepted | release gate must sample audit evidence before rollout and monitor reconciliation after rollout |
