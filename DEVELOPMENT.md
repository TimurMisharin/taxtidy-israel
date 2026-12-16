# Develop and package TaxTidy Israel

For installation, see the [quick start](README.md). Run the commands below from the project root.

Edit the [shared skill](taxtidy-israel/skills/taxtidy-israel/SKILL.md) once. The [catalog](.agents/plugins/marketplace.json) and all four ZIPs use it. Keep tax records and logs outside the checkout and workspace.

## Prepare the test environment

For the PDF tests, use Tesseract 5.5.4 at `/opt/homebrew/bin/tesseract` and put the [verified language files](taxtidy-israel/SETUP.md#ocr-for-scanned-documents) in `.runtime/tessdata/`. See [third-party notices](THIRD_PARTY_NOTICES.md).

```sh
uv venv --python 3.12.14 .venv
uv pip install --python .venv/bin/python -r requirements-dev.lock
. .venv/bin/activate
python3 -m compileall -q taxtidy-israel/skills/taxtidy-israel/scripts tests tools
python3 -m ruff check taxtidy-israel/skills/taxtidy-israel/scripts tests tools
python3 -m ruff format --check taxtidy-israel/skills/taxtidy-israel/scripts tests tools
python3 -m unittest discover -v -s tests -t .
python3 -m tests.test_acceptance --report dist/synthetic-acceptance.json
```

Tests use fictional data. Use a fresh report filename on each run and keep reports and PDFs out of release archives. Check for skipped tests.

## Build the local CLI bundle

On an Apple Silicon Mac or x86-64 Linux, install [uv](https://docs.astral.sh/uv/getting-started/installation/) and run the following command. CI uses uv 0.13.8.

```sh
uv run --no-project --python 3.15.2 tools/build_cli.py
```

Find the archive and its `.sha256` file in `dist/`. [Install the local CLI](INSTALLATION.md#install-the-local-cli) from that folder. The bundle includes Python 3.15.2 and PyMuPDF Lite. Scans need Tesseract separately.

The builder verifies wheel hashes, extracts the bundle into a new directory and tests the launcher without Python on PATH. It checks the interpreter, native crypto, case creation, summary and a fictional PDF. When dependencies change, check wheel hashes against PyPI for both platforms and update the lockfile with the requirements.

[Builder](tools/build_cli.py) · [Pinned wheels](tools/cli/requirements.lock) · [Build workflow](.github/workflows/bundled-cli.yml)

## Build and check the four ZIPs

```sh
python3 tools/package_skill.py check
python3 tools/package_skill.py build dist/taxtidy-israel-plugin.zip
python3 tools/package_skill.py check-archive dist/taxtidy-israel-plugin.zip
python3 tools/package_skill.py build-public dist/taxtidy-israel-openai.zip
python3 tools/package_skill.py check-public-archive dist/taxtidy-israel-openai.zip
python3 tools/package_skill.py build-skill dist/taxtidy-israel-skill-local.zip --profile local
python3 tools/package_skill.py check-skill-archive dist/taxtidy-israel-skill-local.zip --profile local
python3 tools/package_skill.py build-skill dist/taxtidy-israel-skill-hosted.zip --profile hosted
python3 tools/package_skill.py check-skill-archive dist/taxtidy-israel-skill-hosted.zip --profile hosted
```

Each build checks the allowed files and links before writing a ZIP and its SHA-256 checksum. Rebuild with the same toolchain and compare the results.

Standalone skills adjust relative links. Hosted packages include [setup](submission/SETUP.md) and [privacy](PRIVACY.md). The OpenAI ZIP adds [listing metadata](submission/metadata.json) and an icon. Only the desktop CLI includes the password helper. Review [OpenAI's directory requirements](https://developers.openai.com/plugins/deploy/submission) before proposing a listing change.

<details>
<summary>Perplexity upload limits</summary>

For Perplexity, confirm the active account's compressed-upload limit and the documented 20 MB unpacked cap and 1,000-file plugin limit. Standalone intake requires a root-level skill, at most 100 files and a 20 MB cap for both sizes. The packager applies these numerical ceilings to the corresponding public ZIPs. An upload pilot still needs to verify layout, account permissions and access to bundled references. [Plugin intake](https://www.perplexity.ai/help-center/en/articles/2026100802-create-or-upload-a-custom-plugin) · [Skill intake](https://www.perplexity.ai/help-center/en/articles/13914413-how-to-use-computer-skills)

</details>

## Review and release

1. Use a reviewed `main` revision and a clean checkout. Follow the review process in [Contributing](CONTRIBUTING.md).
2. Check published GitHub and OpenAI versions before choosing the release version. Update the plugin manifest and matching skill heading together. The build validates these and uses the manifest version for every target.
3. Rerun checks and build from the reviewed tag. Record the source commit, tag, package version, ZIP name and SHA-256. Record each host version or account surface, route, fixture, date and capability outcome in [Verification](VERIFICATION.md).
4. Repeat clean-session discovery and synthetic guidance checks for each claimed host route. For local execution verify the supported estimate, suppressed figures for unsupported or conflicting inputs, PDF source preservation and manual review, OCR, and resume with a stale estimate. For rollback use private synthetic schema-v1 copies and the previous verified artifact's checksum.
5. Check the dependency audit, both platform builds, licenses, corresponding source and native components. CI uploads artifacts only. Publish reviewed ZIPs and, for CLI releases, both platform tarballs with their matching checksum sidecars through [GitHub Releases](https://github.com/TimurMisharin/taxtidy-israel/releases). Confirm remote assets and their hashes. Record public directory submission, approval and host activation independently.
