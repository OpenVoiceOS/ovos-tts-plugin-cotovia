# ovos-tts-plugin-cotovia

OpenVoiceOS TTS plugin that runs the Cotovia synthesizer for Galician (`gl`) and Spanish (`es`).

## Map

| Path | Content |
|---|---|
| `ovos_tts_plugin_cotovia/__init__.py` | `CotoviaTTSPlugin` and the voice list `CotoviaTTSPluginConfig` |
| `ovos_tts_plugin_cotovia/bin/` | `cotovia` programs for x86_64 and aarch64 |
| `ovos_tts_plugin_cotovia/data/lang/` | Galician and Spanish language data, with its authors and license |
| `ovos_tts_plugin_cotovia/version.py` | Version block that the release workflows write |
| `pyproject.toml` | Metadata and the `opm.tts` and `opm.tts.config` entry points |
| `test/unittests/` | Tests that use a fake `cotovia` program |
| `test/end2end/` | Intelligibility test that needs the Cotovia packages |
| `Dockerfile`, `docker-compose.yml` | Image that runs the plugin in `ovos-tts-server` |
| `docs/` | User documentation, start at `docs/index.md` |

## Commands

```bash
uv venv .venv
uv pip install --python .venv/bin/python --prerelease=allow -e . pytest
.venv/bin/python -m pytest test/unittests   # .github/workflows/build-tests.yml
ruff check .                                # .github/workflows/lint.yml
python3 docs/check_examples.py              # compares the docs with the source
```

`.github/workflows/tts-intelligibility.yml` installs the Debian packages and runs
`test/end2end/test_tts_intelligibility.py`. A low score does not fail the job.

## Rules that a test or a workflow enforces

### Tests and checks

- `test/unittests` asserts the argument list and the standard input that `get_tts` gives to `cotovia`,
  and the `(wav_file, None)` return value.
- `.github/workflows/opm-check.yml` checks the plugin through its entry point.
- `.github/workflows/license_check.yml` and `pip_audit.yml` check the dependencies.

### Releases

- The release workflows own `version.py` and the changelog. Do not edit them by hand.
- A merged pull request to `dev` publishes an alpha (`release_workflow.yml`).
  A pull request that changes only Markdown files at the root, other than `CHANGELOG.md`,
  and pages or images in `docs/` publishes none.
- A push to `master` publishes a stable release (`publish_stable.yml`).
