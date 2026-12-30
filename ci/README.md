# CI setup (one manual step)

The validation workflow is ready in `ci/validate.yml`. It could not be pushed
directly to `.github/workflows/` because the GitHub App used for pushing does
not have workflow-file permission (GitHub returned 403).

To enable CI, move/copy it in GitHub UI or locally:

```bash
mkdir -p .github/workflows
cp ci/validate.yml .github/workflows/validate.yml
git add .github/workflows/validate.yml && git commit -m "Add CI" && git push
```

CI then runs on every push: local validation, Helm lint/template, Terraform
validate, Go test, and a kind-cluster deployment test for core Kubernetes
projects. Until that step, CI has not run on GitHub; local validation passed.
