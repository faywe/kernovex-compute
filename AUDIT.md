# Kernovex Compute — audit findings, 2026-12-15

Scope: actual uploaded archive, 88 files, 41 Python files parsed, 12 notebook JSON files and cell sources scanned, all text files pattern-scanned, all binary files inventoried by hash and size. 26 heuristic matches (not unique or confirmed vulnerabilities). Manual review of high-risk modules and public advisory spot checks performed. Complete line-by-line semantic review, live resolver and full CVE/secret-history scans, asset rights clearance and GPU runtime testing remain incomplete.

| ID | Finding | Status in prepared snapshot |
|---|---|---|
| D01 | AsyncSSH 2.14.1 affected by CVE-2023-48795 | Old runtime lock excluded; SSH provisioning removed |
| D02 | cryptography 41.0.4 affected by CVE-2023-49083 | Old lock excluded; core has no runtime dependencies |
| D03 | Jinja 3.1.2 affected by CVE-2024-22195, CVE-2024-34064, CVE-2024-56201, CVE-2024-56326, CVE-2025-27516 | Legacy templates excluded; no core dependency |
| D04 | idna 3.4 affected by CVE-2024-3651 | Old lock excluded; full dependency scan pending |
| D05 | Training/runtime dependencies and container base not fully locked | Training CLI disabled; online resolution required |
| S01 | internal/ci/setup.py uses unverified curl shell installer, unsigned invoker binary, mutable Docker tag and disables SSH host key checks | Provisioning module replaced with fail-closed stub |
| S02 | internal/ci/cli.py get-ssh-details outputs private key; decode-secrets writes decoded secrets to disk | Blocked CLI functions |
| S03 | static/templates actions interpolate workflow inputs/secrets into shell; builder emits unsafe secret lines; destructive git reset/rm commands | Templates excluded and generation blocked |
| S04 | publish/smoketest actions use mutable action tags and upstream distribution; publishing workflow can publish a package | All upstream active workflows excluded |
| S05 | cfg.py loads project config as executable Python and reads key material; environment override; init.py writes private key | Config load and key reading blocked; key generation blocked |
| S06 | launch.py imports arbitrary experiment Python; checkpoint/model paths and serialized files require trusted inputs | Legacy launch disabled; direct legacy APIs remain unvalidated |
| A01 | docs/static architecture and screenshots, RL notebooks, tutorial notebooks include content whose separate rights are not verified | All removed from distributed snapshot, including original history |
| A02 | Llama 2 and Alpaca referenced in examples have separate model/data terms | Original examples excluded; no weights or datasets bundled |
| A03 | Apache-2.0 requires license and notices, modified-file marking and trademark care | LICENSE/NOTICES preserved; modifications marked; provenance recorded |
| A04 | Name/trademark and retained source provenance beyond upstream declaration | Pending legal review |

Advisory references: https://github.com/advisories/GHSA-hfmc-7525-mj55 ; https://github.com/advisories/GHSA-jfhm-5ghh-2f97 ; https://github.com/advisories/GHSA-h5c8-rqwp-cp95 ; https://github.com/advisories/GHSA-h75v-3vvj-5mfj ; https://github.com/advisories/GHSA-gmj6-6f8f-6699 ; https://github.com/advisories/GHSA-q2x7-8rv6-6q7h ; https://github.com/advisories/GHSA-cpwx-vrp4-4pq7 ; https://github.com/advisories/GHSA-jjg7-2v4v-x38h .

Remaining risk: retained legacy modules are not comprehensively audited, may contain additional insecure operations or missing dependencies, and must not be treated as safe merely because the public CLI is restricted. Review and reimplement before restoring functionality. See SECURITY.md for release gates.


Additional source changes: explicit `weights_only=True, map_location="cpu"` for model checkpoint loads; `trust_remote_code=False` for Mistral loader. These controls are not a substitute for validating PyTorch versions or trusted model/checkpoint provenance. Runtime compatibility is untested.
