# Real-time DevOps Projects

Owner: Purushottam Borase — Cloud/DevOps Engineer (AWS, EKS/Kubernetes, Terraform, Argo CD/Flux, CI/CD, Prometheus/Grafana)

Started: 30 Dec 2026. Real-world DevOps projects covering cloud platforms, GitOps, CI/CD, observability, SRE, security, FinOps, and automation.

## Honesty rule
Nothing here is marked complete until it is actually built, run, and documented with evidence (code + README + screenshots/logs + interview story: problem, design, failure, fix, metric). Existing proof repos are listed only as reuse candidates to verify and extend — they do not count as completed projects.

## Existing proof repos (reuse where they overlap)
- [terraform-aws-eks-platform](https://github.com/purushottam-borase/terraform-aws-eks-platform)
- [gitops-argocd-demo](https://github.com/purushottam-borase/gitops-argocd-demo)
- [sre-observability-lab](https://github.com/purushottam-borase/sre-observability-lab)
- [devsecops-pipeline](https://github.com/purushottam-borase/devsecops-pipeline)
- [go-sre-toolkit](https://github.com/purushottam-borase/go-sre-toolkit)
- [ai-platform-pgvector-rag](https://github.com/purushottam-borase/ai-platform-pgvector-rag)

## Projects

| Project | Status | Reuse candidate |
|---|---|---|
| EKS production cluster Terraform (VPC, IRSA, Karpenter-ready node groups) | Reuse candidate — verify/extend, not counted complete | terraform-aws-eks-platform |
| ArgoCD GitOps multi-env promotion | Reuse candidate — verify/extend, not counted complete | gitops-argocd-demo |
| Blue/green deployment EKS + rollback | Not started | — |
| Canary deployment with Prometheus analysis gate | Not started | — |
| Jenkins pipeline build-scan-deploy quality gates | Not started | — |
| GitHub Actions reusable workflow + OIDC to AWS | Reuse candidate — verify/extend, not counted complete | devsecops-pipeline |
| Terraform modules library with tests | Not started | — |
| Prometheus + Grafana golden signals dashboard | Reuse candidate — verify/extend, not counted complete | sre-observability-lab |
| Alertmanager alerts + runbook | Not started | — |
| CrashLoopBackOff troubleshooting lab (5 scenarios) | Not started | — |
| Helm chart library per-env values | Not started | — |
| External Secrets + AWS Secrets Manager rotation | Not started | — |
| Vault on Kubernetes | Not started | — |
| Ingress NGINX + cert-manager TLS | Not started | — |
| HPA + VPA + load test | Not started | — |
| Pod security standards + NetworkPolicies | Not started | — |
| RBAC least-privilege + audit logs | Not started | — |
| EKS backup/restore Velero drill | Not started | — |
| RDS PostgreSQL Terraform + PITR test | Not started | — |
| Redis cache + failover notes | Not started | — |
| Trivy + SonarQube + dependency scan gates | Reuse candidate — verify/extend, not counted complete | devsecops-pipeline |
| Image signing Cosign + admission check | Not started | — |
| SBOM generation in pipeline | Not started | — |
| Terraform plan approval workflow | Not started | — |
| Drift detection scheduled job + alert | Not started | — |
| Multi-pipeline deployment (app/infra/config) | Not started | — |
| Artifact promotion ECR lifecycle policies | Not started | — |
| Feature flag deployment demo | Not started | — |
| Database migration pipeline with rollback | Not started | — |
| Monorepo path-based CI triggers | Not started | — |
| OpenTelemetry tracing to Tempo/Jaeger | Reuse candidate — verify/extend, not counted complete | sre-observability-lab |
| Log pipeline Loki/Fluent Bit | Not started | — |
| SLO dashboard + error budget burn alert | Not started | — |
| Synthetic uptime checks + status page | Not started | — |
| Incident simulation + blameless postmortem | Not started | — |
| Chaos pod kill / AZ failure game day | Not started | — |
| MTTR dashboard before/after automation | Not started | — |
| Cost dashboard + Kubecost | Not started | — |
| FinOps rightsizing script Python | Not started | — |
| On-call runbook collection (top 10 alerts) | Not started | — |
| AWS landing zone basics | Not started | — |
| S3 + CloudFront static site Terraform + CI | Not started | — |
| Lambda automation cleanup | Not started | — |
| EC2 golden AMI Packer + Ansible | Not started | — |
| Ansible server hardening CIS basics | Not started | — |
| Python CLI EKS health check | Reuse candidate — verify/extend, not counted complete | go-sre-toolkit |
| Bash backup automation + restore verification | Not started | — |
| Azure AKS comparison lab (learning) | Not started | — |
| GCP GKE comparison lab (learning) | Not started | — |
| Multi-cloud Terraform workspace pattern | Not started | — |
| End-to-end production platform capstone | Reuse candidate — verify/extend, not counted complete | terraform-aws-eks-platform + gitops-argocd-demo + sre-observability-lab |
| Healthcare microservices on AWS | Not started | — |
| E-commerce microservices on EKS | Not started | — |
| Custom Kubernetes operator basics (Go learning) | Not started | — |
| AI-assisted incident summarizer with guardrails | Reuse candidate — verify/extend, not counted complete | ai-platform-pgvector-rag |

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
