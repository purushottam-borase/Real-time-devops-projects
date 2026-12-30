# Ansible Server Hardening (CIS Basics)

## What this is
Idempotent hardening: SSH, firewall, fail2ban, auto-updates.

## Components
playbook, handlers

## How to run / test
`ansible-playbook --syntax-check playbook.yml` (CI validates YAML). Run against a test VM first, never blind on prod.

## Failure tested
- Invalid input / missing dependency path is documented in the code or manifest comments.
- Rollback: revert the commit (GitOps) or re-apply the previous version; for Terraform, `terraform plan` before apply and keep state versioned.

## Status (honest)
Built and validated in CI (YAML/Terraform/Python checks, plus a kind cluster apply test for Kubernetes manifests). **Not deployed to AWS/Azure/GCP production** — no cloud account was used. Interview story: problem → design above → failure mode → rollback.
