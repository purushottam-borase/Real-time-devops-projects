# EKS Health Check CLI (Python)
Status: Code + unit tests passing locally (30 Dec 2026). Live EKS run pending AWS access — not claimed deployed.
Checks (via kubectl JSON): nodes Ready, pods not Running/CrashLoop, deployments available<desired. Exit 1 if unhealthy (CI/cron friendly).
Run: python3 eks_health.py --demo   |   python3 eks_health.py (needs kubectl context)
