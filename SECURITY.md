# Security and release checks

This repository contains documentation, placeholder configurations and diagnostic tooling. It contains no deployable secret-bearing backup. Keep private keys, credentials, environment files, host identifiers, raw reports/logs, VM disks and snapshots outside Git.

## Before committing

```sh
git add README.md LICENSE SECURITY.md .gitignore configs docs evidence scripts
python3 scripts/scan-secrets.py --staged
git diff --cached --check
git diff --cached --stat
git diff --cached
```

Review every staged file, including filenames. The scanner reads staged blobs, rejects key/token patterns and unexpected binary files, and reports only locations and categories. It is a conservative local heuristic, not a guarantee that every possible credential is detectable. WireGuard public keys are also rejected so that every published key remains a placeholder.

Images require separate visual and OCR review. No image is currently included. The `.gitignore` is a prevention aid and cannot protect a file already tracked. If a real key is ever committed, stop publication, rotate it and remove it from all affected history before publishing.

## Release status

See [security-review.md](evidence/security-review.md) for the checks actually executed. Report-based incident reconstruction, real screenshots and GitHub publication are pending. Do not turn owner-reported results into independently verified claims without their source evidence.

## Reporting

For a documentation issue, open a GitHub issue without attaching secrets. For suspected exposed credentials, use the repository's private security reporting feature if available; otherwise contact the owner privately. Never post secret values in a public issue.
