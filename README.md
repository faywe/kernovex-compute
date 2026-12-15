<!-- Modified downstream README. Upstream origin and rights retained in PROVENANCE.md and LICENSE. -->
# Kernovex Compute

Kernovex Compute is a Python developer preview for inspecting distributed-training code and creating local experiment scaffolds. The current CLI runs locally and does not provision servers or start GPU training.

**Version 0.3.0 — restricted developer preview, not production-ready.**

Python 3.11 or newer is required. From the checkout:

```sh
python3 -m kernovex.kernovex_cli doctor
python3 -m unittest -v test_preview
python3 audit_release.py
```

The core CLI can also be installed in a fresh virtual environment with `python -m pip install .` after auditing the build environment. It offers `kernovex doctor` and `kernovex init demo`. The latter creates a local scaffold only. Legacy training source is retained for engineering review, but remote provisioning, automatic deployment, credential output, experiment workflow generation and the old training CLI are disabled. No model weights, tutorials, images or upstream publishing workflows are bundled. The Python import namespace is now `kernovex`; upstream API compatibility is not guaranteed.

See [AUDIT.md](AUDIT.md), [SECURITY.md](SECURITY.md), [DEPENDENCIES.md](DEPENDENCIES.md), [PROVENANCE.md](PROVENANCE.md), [LICENSE](LICENSE) and [NOTICES.md](NOTICES.md). The release gate must remain closed until live dependency, license, history, runtime and GPU tests are completed.

## Downstream changes and credits

The Kernovex downstream work includes the CLI, local scaffolding, package namespace, and source-audit checks. [PROVENANCE.md](PROVENANCE.md) identifies the upstream project and base commit. [LICENSE](LICENSE) and [NOTICES.md](NOTICES.md) preserve the original terms and credits.

This archive contains actual modified source files, not a downloader. See `audit/` for the uploaded-file inventory, dependency baseline, static findings and asset disposition.
