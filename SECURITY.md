# Security policy — restricted preview

Do not deploy this preview or connect it to production GPU nodes, credentials or accounts. It is not security-certified. Report issues privately through the eventual repository's security contact (not yet configured). Never include tokens, keys, sensitive data or proprietary weights in reports.

## Release gates

1. Resolve exact dependencies separately for each supported OS/Python/CUDA combination. Audit the full dependency closure, build tools, OS packages, containers and GPU driver stack with current vulnerability databases. Review every advisory, including reachability and fix versions.
2. Run static analysis and full Git-history/working-tree secret scans. Review findings manually. The supplied scanner is a lightweight supplement, not a replacement.
3. Review licenses and source provenance of retained code, every resolved dependency, generated artifact, model and dataset. Keep original notices; verify the downstream name.
4. Reimplement remote provisioning using authenticated host keys, least privilege, restricted SSH identities, safe subprocess argument handling, pinned hashes/digests and secure secret injection. Never print or persist raw private keys. Do not restore the old workflow templates.
5. Reimplement validated training input, safe path handling, trusted model sources and safe serialization. Add isolated CPU and real multi-GPU failure/recovery tests before enabling any execution. The retained legacy Python modules are not a sandbox and must not be imported/executed on untrusted inputs.
6. Only after human review, enable CI with least permissions, immutable action SHAs, no implicit deployments, protected branches and required checks. Configure secret scanning and dependency updates on the destination repository.

No public push, external download, SSH connection or training run occurred while preparing this source archive. No CI/CD is installed.
