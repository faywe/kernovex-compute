# Dependency review

Upstream Poetry lock inventory (21 distributions): anyio 3.7.1; asyncer 0.0.2; asyncssh 2.14.1; bcrypt 4.0.1; cffi 1.16.0; click 8.1.7; colorama 0.4.6; cryptography 41.0.4; exceptiongroup 1.1.3; fido2 1.1.2; idna 3.4; jinja2 3.1.2; libnacl 2.1.0; libsodium 2.6.1; markupsafe 2.1.3; pycparser 2.21; pyopenssl 23.2.0; python-dotenv 1.0.0; pyyaml 6.0.1; sniffio 1.3.0; typing-extensions 4.8.0.

Original scaffold pins: optimum 1.13.2, wandb 0.15.11, polars 0.19.3, peft 0.5.0, datasets 2.14.5 and higgsfield 0.0.3. Torch, Transformers, GPU drivers, Docker base and invoker binary were not fully resolved by that lock. NOTICES.md also differs from some actual pinned versions; retain it but generate a new verified notice inventory before release.

The preview's core CLI has no third-party runtime requirements. Legacy training source is retained but not installed with its training stack; original lock was removed, not silently treated as current. The training input list is illustrative only, not a working or safe lock. Python 3.11+ is a downstream choice, not a validated upstream GPU compatibility statement. setuptools is a build dependency and must be scanned independently.

## Online verification (not run here)

Use an isolated environment on the intended target. Install trusted, reviewed scanner versions and record their versions. For example:

```sh
python3 -m venv .audit-venv
. .audit-venv/bin/activate
python -m pip install pip-audit pip-tools bandit
mkdir -p .audit
pip-compile --generate-hashes --output-file .audit/training.lock requirements-training.in
pip-audit --strict -r .audit/training.lock --require-hashes -f json -o .audit/dependency-audit.json
bandit -r kernovex -f json -o .audit/bandit.json
```

The dependency resolver must be pointed at the appropriate trusted CUDA wheel index if required. Audit build tooling and all installed packages separately (`pip-audit --strict`), and use a container scanner (e.g. Trivy) after selecting a digest-pinned base. Generate an SBOM with a trusted tool for the actual resolved build, and run a history-aware scanner such as Gitleaks. No audit output is fabricated by this kit. Nonzero scanner exit status blocks release; zero is not a guarantee of safety. No training environment has been resolved or tested here.
