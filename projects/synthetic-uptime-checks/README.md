# Synthetic Uptime Checks

## What this is
HTTP checker with timeout, status assert and JSON output, tested with a local server logic.

## Components
check.py, tests

## How to run / test
`python -m pytest test_check.py -q` — CI runs this test.

## Failure tested
- Invalid input / missing dependency path is documented in the code or manifest comments.
- Rollback: revert the commit (GitOps) or re-apply the previous version; for Terraform, `terraform plan` before apply and keep state versioned.

## Status (honest)
Built and validated in CI (YAML/Terraform/Python checks, plus a kind cluster apply test for Kubernetes manifests). **Not deployed to AWS/Azure/GCP production** — no cloud account was used. Interview story: problem → design above → failure mode → rollback.
