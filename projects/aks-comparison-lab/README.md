# Azure AKS Comparison Lab (Learning)

## What this is
AKS cluster Terraform for learning comparison with EKS. Learning only, no production claim.

## Components
AKS, node pool

## How to run / test
`terraform init -backend=false && terraform validate` (CI runs this). Real apply needs your own cloud account and a reviewed plan — not done here.

## Failure tested
- Invalid input / missing dependency path is documented in the code or manifest comments.
- Rollback: revert the commit (GitOps) or re-apply the previous version; for Terraform, `terraform plan` before apply and keep state versioned.

## Status (honest)
Built and validated in CI (YAML/Terraform/Python checks, plus a kind cluster apply test for Kubernetes manifests). **Not deployed to AWS/Azure/GCP production** — no cloud account was used. Interview story: problem → design above → failure mode → rollback.
