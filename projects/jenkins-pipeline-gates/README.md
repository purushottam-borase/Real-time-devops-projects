# Jenkins Pipeline with Quality Gates

## What this is
Declarative pipeline: build, test, scan, deploy with manual approval.

## Components
Jenkinsfile, stages, quality gate, approval

## How to run / test
Point a Jenkins pipeline job at this Jenkinsfile. Scan gate fails build on CRITICAL; deploy needs manual approval.

## Failure tested
- Invalid input / missing dependency path is documented in the code or manifest comments.
- Rollback: revert the commit (GitOps) or re-apply the previous version; for Terraform, `terraform plan` before apply and keep state versioned.

## Status (honest)
Built and validated in CI (YAML/Terraform/Python checks, plus a kind cluster apply test for Kubernetes manifests). **Not deployed to AWS/Azure/GCP production** — no cloud account was used. Interview story: problem → design above → failure mode → rollback.
