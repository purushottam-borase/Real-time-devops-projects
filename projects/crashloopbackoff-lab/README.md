# CrashLoopBackOff Troubleshooting Lab
Status: Locally validated manifests (30 Dec 2026) — NOT yet deployed to a cluster.
Problem: practice diagnosing 5 common CrashLoop causes before touching prod.
Scenarios: 01 bad command, 02 missing ConfigMap key, 03 failing liveness probe, 04 OOMKilled (low memory limit), 05 missing Secret.
Run (when cluster available): kubectl apply -f manifests/ ; kubectl get pods -n crashloop-lab -w
Diagnose: kubectl describe pod, kubectl logs --previous, kubectl get events --sort-by=.lastTimestamp
Rollback/cleanup: kubectl delete namespace crashloop-lab
Interview story: restore first, check previous logs + events, fix root cause, verify restart count stops.
