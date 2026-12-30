# Trivy + SonarQube Scan Gates

## What this is
CI gates: Trivy image scan fails on CRITICAL, SonarQube quality gate.

## Components
GitHub Actions, Trivy, Sonar

## How to run / test
Copy `workflow.yml` to `.github/workflows/` in the app repo. CI here YAML-validates it; the gate command is documented above.

## Failure tested
- Invalid input / missing dependency path is documented in the code or manifest comments.
- Rollback: revert the commit (GitOps) or re-apply the previous version; for Terraform, `terraform plan` before apply and keep state versioned.

## Status (honest)
Built and validated in CI (YAML/Terraform/Python checks, plus a kind cluster apply test for Kubernetes manifests). **Not deployed to AWS/Azure/GCP production** — no cloud account was used. Interview story: problem → design above → failure mode → rollback.
