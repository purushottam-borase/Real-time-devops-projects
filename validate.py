#!/usr/bin/env python3
"""Validate every project: YAML/JSON parse, python tests, bash backup test."""
import glob, json, os, subprocess, sys
import yaml
root = os.path.join(os.path.dirname(__file__), "projects")
errors = []
for path in glob.glob(root + "/**/*.y*ml", recursive=True):
    if "/templates/" in path: continue  # Helm Go-templates, linted by helm in CI
    try:
        list(yaml.safe_load_all(open(path)))
    except Exception as e:
        errors.append(f"{path}: {e}")
for path in glob.glob(root + "/**/*.json", recursive=True):
    try:
        json.load(open(path))
    except Exception as e:
        errors.append(f"{path}: {e}")
for test in glob.glob(root + "/**/test_*.py", recursive=True):
    code = "import importlib.util,sys; spec=importlib.util.spec_from_file_location('t', sys.argv[1]); m=importlib.util.module_from_spec(spec); sys.path.insert(0, sys.argv[2]); spec.loader.exec_module(m); [getattr(m,n)() for n in dir(m) if n.startswith('test_')]; print('ok')"
    r = subprocess.run([sys.executable, "-c", code, test, os.path.dirname(test)],
                       cwd=os.path.dirname(test), capture_output=True, text=True)
    if r.returncode:
        errors.append(f"{test}:\n{r.stdout}{r.stderr}")
# bash backup smoke test
import tempfile
with tempfile.TemporaryDirectory() as td:
    os.makedirs(f"{td}/src"); open(f"{td}/src/a.txt", "w").write("hello")
    r = subprocess.run(["bash", f"{root}/bash-backup-restore/backup.sh", f"{td}/src", f"{td}/out"],
                       capture_output=True, text=True)
    if r.returncode or "verified" not in r.stdout:
        errors.append(f"backup.sh failed: {r.stdout} {r.stderr}")
projects = [d for d in os.listdir(root) if os.path.isdir(os.path.join(root, d))]
print(f"{len(projects)} project folders checked")
if errors:
    print("\n".join(errors)); sys.exit(1)
print("ALL CHECKS PASSED")
