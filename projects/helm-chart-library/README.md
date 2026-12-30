# Helm Chart Library — webapp
Status: Chart written + YAML-validated locally (30 Dec 2026). helm lint/template pending (helm not installed here) — NOT deployed.
Per-env values: values-dev.yaml / values-prod.yaml. Includes Deployment, Service, HPA, Ingress (optional), probes, resources, pod security context.
Run: helm lint charts/webapp && helm template webapp charts/webapp -f charts/webapp/values-prod.yaml
