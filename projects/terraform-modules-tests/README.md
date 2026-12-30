# Terraform Modules Library with Tests

## What this is
Reusable S3 bucket module with variables, outputs and native test file.

## Components
module, variables, outputs, .tftest.hcl

## How to run / test
`terraform init -backend=false && terraform validate` (CI runs this). Real apply needs your own cloud account and a reviewed plan — not done here.

## Failure tested
- Invalid input / missing dependency path is documented in the code or manifest comments.
- Rollback: revert the commit (GitOps) or re-apply the previous version; for Terraform, `terraform plan` before apply and keep state versioned.

## Status (honest)
Built and validated in CI (YAML/Terraform/Python checks, plus a kind cluster apply test for Kubernetes manifests). **Not deployed to AWS/Azure/GCP production** — no cloud account was used. Interview story: problem → design above → failure mode → rollback.
