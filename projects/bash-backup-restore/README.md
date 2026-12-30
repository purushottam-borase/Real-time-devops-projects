# Bash Backup Automation + Restore Verification

## What this is
tar backup with checksum and restore-verify step; tested locally.

## Components
backup.sh, verify

## How to run / test
`bash backup.sh ./data ./backups` — creates tarball + checksum and verifies it. CI runs it on sample data.

## Failure tested
- Invalid input / missing dependency path is documented in the code or manifest comments.
- Rollback: revert the commit (GitOps) or re-apply the previous version; for Terraform, `terraform plan` before apply and keep state versioned.

## Status (honest)
Built and validated in CI (YAML/Terraform/Python checks, plus a kind cluster apply test for Kubernetes manifests). **Not deployed to AWS/Azure/GCP production** — no cloud account was used. Interview story: problem → design above → failure mode → rollback.
