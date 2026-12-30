# FinOps Rightsizing Script

## What this is
Finds over-provisioned workloads from usage CSV and estimates savings, with tests.

## Components
rightsizing.py, tests, sample CSV

## How to run / test
`python -m pytest test_rightsizing.py -q` — CI runs this test.

## Failure tested
- Invalid input / missing dependency path is documented in the code or manifest comments.
- Rollback: revert the commit (GitOps) or re-apply the previous version; for Terraform, `terraform plan` before apply and keep state versioned.

## Status (honest)
Built and validated in CI (YAML/Terraform/Python checks, plus a kind cluster apply test for Kubernetes manifests). **Not deployed to AWS/Azure/GCP production** — no cloud account was used. Interview story: problem → design above → failure mode → rollback.
