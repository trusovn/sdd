# Discovery - invoice-approval-guardrails

## 1. Trigger

Discovery was created because release authority, vendor compliance state, and audit evidence are
operationally high-risk finance controls.

## 5. Edge Cases

- A vendor compliance hold arrives after an approver opens the invoice but before release.
- The same approver attempts to satisfy both approval slots on a high-value invoice.
- Audit storage is delayed while the release decision succeeds or fails.

## 6. Failure Modes

- Stale vendor-compliance state permits an invalid release.
- A denied release attempt is not written to the audit trail, so auditors cannot reconstruct abuse.
- Conservative holds delay legitimate invoices and create manual override pressure.

## 7. Risk Register

| ID | Risk | Severity | Status | Mitigation seed |
|---|---|---|---|---|
| R-01 | Stale vendor-compliance state permits an invalid release | High | Open | verify release re-checks compliance state and emits a freshness signal |
| R-02 | Denied release attempts are missing from audit evidence | Medium | Open | verify denied attempts produce audit evidence and sampling can find it |
| R-03 | Legitimate invoices are delayed by conservative holds | Low | Open | monitor compliant invoice review time during pilot |

## 8. Measurement Seeds

- `invoice_release_blocked` with reason and actor role.
- `invoice_review_completed` with elapsed review time.
- Audit reconciliation report over release attempts and denied release attempts.
