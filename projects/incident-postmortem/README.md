# Incident Simulation + Blameless Postmortem

## What this is
Game-day script and postmortem template with timeline and actions.

## Components
simulation steps, postmortem template

## How to run / test
Read NOTES.md; use the checklist in a game day / postmortem. No code to deploy.

## Failure tested
- Invalid input / missing dependency path is documented in the code or manifest comments.
- Rollback: revert the commit (GitOps) or re-apply the previous version; for Terraform, `terraform plan` before apply and keep state versioned.

## Status (honest)
Built and validated in CI (YAML/Terraform/Python checks, plus a kind cluster apply test for Kubernetes manifests). **Not deployed to AWS/Azure/GCP production** — no cloud account was used. Interview story: problem → design above → failure mode → rollback.
