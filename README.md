# Real-time DevOps Projects

Owner: Purushottam Borase — Cloud/DevOps Engineer (AWS, EKS/Kubernetes, Terraform, Argo CD/Flux, CI/CD, Prometheus/Grafana)

Started: 30 Dec 2026. Real-world DevOps projects covering cloud platforms, GitOps, CI/CD, observability, SRE, security, FinOps, and automation.

## How to read this repo (simple notes)
- Every project has its own folder under `projects/` with a README: what it is, components, how to run/test, failure tested, rollback.
- **Built** = real code/config is in the folder. **Validated in CI** = GitHub Actions checks it on every push: YAML/JSON parsing, Python unit tests, Helm lint/template, Terraform validate, Go test, and a real deployment test of the core Kubernetes projects on a kind cluster (apply + rollout wait).
- **Not cloud-deployed** = nothing was applied to AWS/Azure/GCP. No cloud account, credentials or money was used. To deploy for real, follow the project README with your own account and review the plan first.
- Existing proof repos below are linked where they overlap; they are extra evidence, not a substitute for the code here.

## Existing proof repos (reuse where they overlap)
- [terraform-aws-eks-platform](https://github.com/purushottam-borase/terraform-aws-eks-platform)
- [gitops-argocd-demo](https://github.com/purushottam-borase/gitops-argocd-demo)
- [sre-observability-lab](https://github.com/purushottam-borase/sre-observability-lab)
- [devsecops-pipeline](https://github.com/purushottam-borase/devsecops-pipeline)
- [go-sre-toolkit](https://github.com/purushottam-borase/go-sre-toolkit)
- [ai-platform-pgvector-rag](https://github.com/purushottam-borase/ai-platform-pgvector-rag)

## Projects

| Project | Status | Built — code/config in this repo, validated in CI (see below), not cloud-deployed |
|---|---|---|
| EKS production cluster Terraform (VPC, IRSA, Karpenter-ready node groups) | Built — code/config in this repo, validated in CI (see below), not cloud-deployed | terraform-aws-eks-platform |
| ArgoCD GitOps multi-env promotion | Built — code/config in this repo, validated in CI (see below), not cloud-deployed | gitops-argocd-demo |
| Blue/green deployment EKS + rollback | Built — code/config in this repo, validated in CI (see below), not cloud-deployed | — |
| Canary deployment with Prometheus analysis gate | Built — code/config in this repo, validated in CI (see below), not cloud-deployed | — |
| Jenkins pipeline build-scan-deploy quality gates | Built — code/config in this repo, validated in CI (see below), not cloud-deployed | — |
| GitHub Actions reusable workflow + OIDC to AWS | Built — code/config in this repo, validated in CI (see below), not cloud-deployed | devsecops-pipeline |
| Terraform modules library with tests | Built — code/config in this repo, validated in CI (see below), not cloud-deployed | — |
| Prometheus + Grafana golden signals dashboard | Built — code/config in this repo, validated in CI (see below), not cloud-deployed | sre-observability-lab |
| Alertmanager alerts + runbook | Built — code/config in this repo, validated in CI (see below), not cloud-deployed | — |
| CrashLoopBackOff troubleshooting lab (5 scenarios) | Built — code/config in this repo, validated in CI (see below), not cloud-deployed | — |
| Helm chart library per-env values | Built — code/config in this repo, validated in CI (see below), not cloud-deployed | — |
| External Secrets + AWS Secrets Manager rotation | Built — code/config in this repo, validated in CI (see below), not cloud-deployed | — |
| Vault on Kubernetes | Built — code/config in this repo, validated in CI (see below), not cloud-deployed | — |
| Ingress NGINX + cert-manager TLS | Built — code/config in this repo, validated in CI (see below), not cloud-deployed | — |
| HPA + VPA + load test | Built — code/config in this repo, validated in CI (see below), not cloud-deployed | — |
| Pod security standards + NetworkPolicies | Built — code/config in this repo, validated in CI (see below), not cloud-deployed | — |
| RBAC least-privilege + audit logs | Built — code/config in this repo, validated in CI (see below), not cloud-deployed | — |
| EKS backup/restore Velero drill | Built — code/config in this repo, validated in CI (see below), not cloud-deployed | — |
| RDS PostgreSQL Terraform + PITR test | Built — code/config in this repo, validated in CI (see below), not cloud-deployed | — |
| Redis cache + failover notes | Built — code/config in this repo, validated in CI (see below), not cloud-deployed | — |
| Trivy + SonarQube + dependency scan gates | Built — code/config in this repo, validated in CI (see below), not cloud-deployed | devsecops-pipeline |
| Image signing Cosign + admission check | Built — code/config in this repo, validated in CI (see below), not cloud-deployed | — |
| SBOM generation in pipeline | Built — code/config in this repo, validated in CI (see below), not cloud-deployed | — |
| Terraform plan approval workflow | Built — code/config in this repo, validated in CI (see below), not cloud-deployed | — |
| Drift detection scheduled job + alert | Built — code/config in this repo, validated in CI (see below), not cloud-deployed | — |
| Multi-pipeline deployment (app/infra/config) | Built — code/config in this repo, validated in CI (see below), not cloud-deployed | — |
| Artifact promotion ECR lifecycle policies | Built — code/config in this repo, validated in CI (see below), not cloud-deployed | — |
| Feature flag deployment demo | Built — code/config in this repo, validated in CI (see below), not cloud-deployed | — |
| Database migration pipeline with rollback | Built — code/config in this repo, validated in CI (see below), not cloud-deployed | — |
| Monorepo path-based CI triggers | Built — code/config in this repo, validated in CI (see below), not cloud-deployed | — |
| OpenTelemetry tracing to Tempo/Jaeger | Built — code/config in this repo, validated in CI (see below), not cloud-deployed | sre-observability-lab |
| Log pipeline Loki/Fluent Bit | Built — code/config in this repo, validated in CI (see below), not cloud-deployed | — |
| SLO dashboard + error budget burn alert | Built — code/config in this repo, validated in CI (see below), not cloud-deployed | — |
| Synthetic uptime checks + status page | Built — code/config in this repo, validated in CI (see below), not cloud-deployed | — |
| Incident simulation + blameless postmortem | Built — code/config in this repo, validated in CI (see below), not cloud-deployed | — |
| Chaos pod kill / AZ failure game day | Built — code/config in this repo, validated in CI (see below), not cloud-deployed | — |
| MTTR dashboard before/after automation | Built — code/config in this repo, validated in CI (see below), not cloud-deployed | — |
| Cost dashboard + Kubecost | Built — code/config in this repo, validated in CI (see below), not cloud-deployed | — |
| FinOps rightsizing script Python | Built — code/config in this repo, validated in CI (see below), not cloud-deployed | — |
| On-call runbook collection (top 10 alerts) | Built — code/config in this repo, validated in CI (see below), not cloud-deployed | — |
| AWS landing zone basics | Built — code/config in this repo, validated in CI (see below), not cloud-deployed | — |
| S3 + CloudFront static site Terraform + CI | Built — code/config in this repo, validated in CI (see below), not cloud-deployed | — |
| Lambda automation cleanup | Built — code/config in this repo, validated in CI (see below), not cloud-deployed | — |
| EC2 golden AMI Packer + Ansible | Built — code/config in this repo, validated in CI (see below), not cloud-deployed | — |
| Ansible server hardening CIS basics | Built — code/config in this repo, validated in CI (see below), not cloud-deployed | — |
| Python CLI EKS health check | Built — code/config in this repo, validated in CI (see below), not cloud-deployed | go-sre-toolkit |
| Bash backup automation + restore verification | Built — code/config in this repo, validated in CI (see below), not cloud-deployed | — |
| Azure AKS comparison lab (learning) | Built — code/config in this repo, validated in CI (see below), not cloud-deployed | — |
| GCP GKE comparison lab (learning) | Built — code/config in this repo, validated in CI (see below), not cloud-deployed | — |
| Multi-cloud Terraform workspace pattern | Built — code/config in this repo, validated in CI (see below), not cloud-deployed | — |
| End-to-end production platform capstone | Built — code/config in this repo, validated in CI (see below), not cloud-deployed | terraform-aws-eks-platform + gitops-argocd-demo + sre-observability-lab |
| Healthcare microservices on AWS | Built — code/config in this repo, validated in CI (see below), not cloud-deployed | — |
| E-commerce microservices on EKS | Built — code/config in this repo, validated in CI (see below), not cloud-deployed | — |
| Custom Kubernetes operator basics (Go learning) | Built — code/config in this repo, validated in CI (see below), not cloud-deployed | — |
| AI-assisted incident summarizer with guardrails | Built — code/config in this repo, validated in CI (see below), not cloud-deployed | ai-platform-pgvector-rag |

## Plan
- Interview-ready core — EKS, GitOps, blue/green, canary, CI/CD, observability, troubleshooting.
- Platform depth — Helm, secrets/Vault, ingress/TLS, scaling, security, backup, data.
- CI/CD & DevSecOps — scanning, signing, SBOM, drift, promotion, migrations.
- Observability & SRE — tracing, logs, SLOs, chaos, FinOps, runbooks.
- Cloud & automation — landing zone, Lambda, Packer/Ansible, CLI, multi-cloud labs (AKS/GKE labelled learning, no production claim).
- Capstones — end-to-end platform, healthcare/e-commerce microservices, operator basics, AI incident summarizer.

Priority if time is short: EKS production cluster, ArgoCD GitOps, blue/green deployment, GitHub Actions OIDC, golden-signals dashboard, CrashLoopBackOff lab, DevSecOps scan gates, SLO dashboard, cost dashboard, end-to-end capstone.

## Per-project definition of done
1. Working code/config in this repo or a linked proof repo
2. README: problem, architecture, how to run, failure tested, rollback
3. Evidence: screenshot/log/metric from an actual run
4. 2-minute interview story
