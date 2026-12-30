#!/bin/sh
# Usage: ./diagnose.sh <pod> [namespace]
set -eu
POD="${1:?pod name required}"; NS="${2:-crashloop-lab}"
kubectl -n "$NS" get pod "$POD" -o wide
kubectl -n "$NS" describe pod "$POD" | tail -40
kubectl -n "$NS" logs "$POD" --previous --tail=100 || true
kubectl -n "$NS" get events --sort-by=.lastTimestamp | tail -20
