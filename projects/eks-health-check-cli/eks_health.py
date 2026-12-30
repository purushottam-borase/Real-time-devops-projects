#!/usr/bin/env python3
import argparse, json, subprocess, sys
def evaluate(nodes, pods, deployments):
    issues=[]
    for n in nodes:
        ready=any(c["type"]=="Ready" and c["status"]=="True" for c in n["status"]["conditions"])
        if not ready: issues.append(f"node {n['metadata']['name']} NotReady")
    for p in pods:
        phase=p["status"]["phase"]
        restarts=sum(c.get("restartCount",0) for c in p["status"].get("containerStatuses",[]))
        if phase not in ("Running","Succeeded"): issues.append(f"pod {p['metadata']['namespace']}/{p['metadata']['name']} phase={phase}")
        if restarts>=5: issues.append(f"pod {p['metadata']['namespace']}/{p['metadata']['name']} restarts={restarts}")
    for d in deployments:
        want=d["spec"]["replicas"]; have=d["status"].get("availableReplicas",0)
        if have<want: issues.append(f"deployment {d['metadata']['namespace']}/{d['metadata']['name']} available {have}/{want}")
    return issues
def kubectl_json(args):
    out=subprocess.check_output(["kubectl"]+args+["-o","json"],text=True); return json.loads(out)["items"]
DEMO=([{"metadata":{"name":"node-1"},"status":{"conditions":[{"type":"Ready","status":"True"}]}}],
 [{"metadata":{"name":"api-abc","namespace":"prod"},"status":{"phase":"Running","containerStatuses":[{"restartCount":0}]}}],
 [{"metadata":{"name":"api","namespace":"prod"},"spec":{"replicas":2},"status":{"availableReplicas":2}}])
def main():
    ap=argparse.ArgumentParser(); ap.add_argument("--demo",action="store_true"); a=ap.parse_args()
    data=DEMO if a.demo else (kubectl_json(["get","nodes"]),kubectl_json(["get","pods","-A"]),kubectl_json(["get","deployments","-A"]))
    issues=evaluate(*data)
    if issues:
        print("UNHEALTHY"); [print("-",i) for i in issues]; return 1
    print("HEALTHY: nodes Ready, pods Running, deployments available"); return 0
if __name__=="__main__": sys.exit(main())
