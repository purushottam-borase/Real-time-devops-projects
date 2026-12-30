# GitHub Actions Reusable Workflow + OIDC to AWS
Status: Workflow YAML-validated locally (30 Dec 2026). Live run pending AWS OIDC role — not claimed deployed.
No long-lived AWS keys: id-token permission + aws-actions/configure-aws-credentials role assumption, Trivy scan gate, ECR push, deploy job separated with environment approval.
