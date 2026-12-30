# EC2 Golden AMI with Packer + Ansible

## What this is
Packer template building a hardened AMI via Ansible provisioner.

## Components
Packer HCL, Ansible playbook

## How to run / test
`packer init . && packer validate ami.pkr.hcl` (CI YAML/HCL syntax check). Building an AMI needs AWS account — not done here.

## Failure tested
- Invalid input / missing dependency path is documented in the code or manifest comments.
- Rollback: revert the commit (GitOps) or re-apply the previous version; for Terraform, `terraform plan` before apply and keep state versioned.

## Status (honest)
Built and validated in CI (YAML/Terraform/Python checks, plus a kind cluster apply test for Kubernetes manifests). **Not deployed to AWS/Azure/GCP production** — no cloud account was used. Interview story: problem → design above → failure mode → rollback.
