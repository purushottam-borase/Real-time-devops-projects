# External Secrets + AWS Secrets Manager

## What this is
ExternalSecret syncing AWS Secrets Manager into Kubernetes with refresh interval.

## Components
ExternalSecret, SecretStore, rotation notes

## How to run / test
`kubectl apply --dry-run=client -f manifests.yaml` locally; CI applies it to a kind cluster and waits for rollout. CRDs (ArgoCD/PrometheusRule/ExternalSecret/Velero/Chaos) are validated as YAML in CI and need their operators installed on a real cluster.

## Failure tested
- Invalid input / missing dependency path is documented in the code or manifest comments.
- Rollback: revert the commit (GitOps) or re-apply the previous version; for Terraform, `terraform plan` before apply and keep state versioned.

## Status (honest)
Built and validated in CI (YAML/Terraform/Python checks, plus a kind cluster apply test for Kubernetes manifests). **Not deployed to AWS/Azure/GCP production** — no cloud account was used. Interview story: problem → design above → failure mode → rollback.
