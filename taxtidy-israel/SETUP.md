# TaxTidy Israel setup

**Before installation or activation, read the [bilingual legal notice](LICENSE-NOTICE.md).** TaxTidy is a general-purpose aid provided as is. It does not replace tax, legal, financial, accounting, or other professional advice. See the [AGPL-3.0-only license](LICENSE) and [third-party notices](THIRD_PARTY_NOTICES.md).

## Start in chat

Install the plugin or skill for your host, open a new conversation and give it a tax year and a goal. Use fictional data for hosted pilots. For other cases start with aliases and totals. Confirm redaction before any file or excerpt is read. You retrieve records, access accounts, send messages and file. [Privacy notice](https://github.com/TimurMisharin/taxtidy-israel/blob/main/PRIVACY.md) Hebrew is the default. Ask for English, Russian or Arabic to keep the official Hebrew form names alongside your preferred language. [Host installation guide](https://github.com/TimurMisharin/taxtidy-israel/blob/main/INSTALLATION.md)

> Help me prepare a checklist for a fictional 2025 refund claim with two employers. Answer in English. Which figures do I need from each טופס 106?

## Install the local CLI

These optional instructions are for the taxpayer running commands on their own computer. Installing a skill does not install a CLI or grant account access.

Use a release that lists a CLI tarball and checksum for your executor. Apple Silicon macOS uses `macos-arm64` and x86-64 Linux uses `linux-x86_64`. Verify the checksum, extract the full directory and add it to PATH. The launcher uses its own Python 3.15.2 and PDF libraries. Only maintainers building that archive need uv. [Download and verify](https://github.com/TimurMisharin/taxtidy-israel/blob/main/INSTALLATION.md#install-the-local-cli)

## Your first local case

Use single-user POSIX storage outside your checkout, installed plugin and active workspace. Pick a private parent under your home directory and use an alias for the taxpayer. In a private shell, the following creates a fresh practice folder every time. Keep the printed case path for your next session.

```sh
umask 077
practice=$(mktemp -d "$HOME/taxtidy-practice.XXXXXXXX")
case_root="$(cd "$practice" && pwd -P)/case"
taxtidy init --case-root "$case_root" --taxpayer-id fictional-taxpayer --years 2025 --language en --synthetic
taxtidy summary --case-root "$case_root"
printf '%s\n' "$case_root"
```

`init` returns a case ID and revision. The summary lists 2025, with no current estimate or verified filing. The CLI requires a new directory for `init`. To reopen this case in another shell, set `case_root` to the saved path first.

```sh
taxtidy resume --case-root "$case_root" --language ru
```

To work through a completed estimate, import fictional reviewed evidence from the [worked example](DEMO.md). For your own evidence, use the [case format and input template](skills/taxtidy-israel/references/case-format.md).

## Inspect a PDF

Place an authorized fictional, text-based PDF at `$practice/sample.pdf` and use the case above. The command prints JSON. Check the document status, compare the original and working copy, and verify the year, amounts, signs and blank fields. Use `review-document` to record the actual review. Monetary evidence has its own import step. [PDF review and input format](skills/taxtidy-israel/references/pdf-workflow.md)

```sh
taxtidy pdf --case-root "$case_root" --input "$practice/sample.pdf" \
  --owner fictional-taxpayer --tax-year 2025 --purpose annual-employer-certificate --authorized
```

Every plugin, skill and source install rejects encrypted PDFs. Only the separate CLI tarball supports an authorized protected PDF through a concealed terminal prompt on your computer. Keep passwords out of chat, command arguments and case files.

## OCR for scanned documents

For scans, separately provide Tesseract 5.5.4 and the official `heb`, `eng`, `osd` models. Pass absolute paths using `--tesseract` and `--tessdata-dir`. The tested models are from [tessdata_fast revision 87416418657359cb625c412a48b6e1d6d41c29bd](https://github.com/tesseract-ocr/tessdata_fast/tree/87416418657359cb625c412a48b6e1d6d41c29bd), with its Apache-2.0 LICENSE. Models are excluded from the archive. Compare the downloaded files with these hashes before use.

| File | SHA-256 |
|---|---|
| heb.traineddata | 11f9e43ab227f786352a50f75c94c2e9906f1baba86d93276da19da7ce0904db |
| eng.traineddata | 7d4322bd2a7749724879683fc3912cb542f19906c83bcc1a52132556427170b2 |
| osd.traineddata | 9cf5d576fcc47564f11265841e5ca839001e7e6f38ff7f7aacf46d15a96b00ff |
| LICENSE | cfc7749b96f63bd31c3c42b5c471bf756814053e847c10f3eb003417bc523d30 |

Add both options to the PDF command for scanned pages. Replace the paths with the installed executable and the directory containing the three verified model files.

```sh
taxtidy pdf --case-root "$case_root" --input "$practice/scan.pdf" \
  --owner fictional-taxpayer --tax-year 2025 --purpose annual-employer-certificate --authorized \
  --tesseract /absolute/path/to/tesseract --tessdata-dir /absolute/path/to/tessdata
```

## Running from source

For a source installation, prepare an isolated Python 3.15.2 or 3.12.14 environment. From the bundled `skills/taxtidy-israel` directory, run the commands below using that environment. For the unencrypted examples above, substitute `python3 scripts/taxtidy.py` for `taxtidy`. [Pinned requirements](skills/taxtidy-israel/requirements.txt)

```sh
python3 -m pip install -r requirements.txt
python3 scripts/taxtidy.py --help
```

## If a command stops

| Symptom | What to check |
| --- | --- |
| Shell cannot find `taxtidy` | Run the launcher by its full path. Add the extracted directory to the PATH of the shell or agent actually running the command. |
| Case path or permissions rejected | Use the resolved absolute path outside the workspace, with a user-owned case directory at mode 0700. For an existing case, use `resume`. |
| No current estimate | Read the blockers, reconcile conflicting or incomplete evidence, then recalculate a supported 2025 case. |
| OCR fails or misreads a number | Check the executable and model paths. Compare the page visually before recording any figure. |
