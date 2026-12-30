# AI-Assisted Incident Summarizer with Guardrails

## What this is
Summarizes incident notes with redaction guardrails; no external AI call, tested.

## Components
summarize.py, redaction, tests

## How to run / test
`python -m pytest test_summarize.py -q` — CI runs this test.

## Failure tested
- Invalid input / missing dependency path is documented in the code or manifest comments.
- Rollback: revert the commit (GitOps) or re-apply the previous version; for Terraform, `terraform plan` before apply and keep state versioned.

## Status (honest)
Built and validated in CI (YAML/Terraform/Python checks, plus a kind cluster apply test for Kubernetes manifests). **Not deployed to AWS/Azure/GCP production** — no cloud account was used. Interview story: problem → design above → failure mode → rollback.
