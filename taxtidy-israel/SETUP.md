# Start with TaxTidy Israel

**Before installation or activation, read the [bilingual legal notice](LICENSE-NOTICE.md).** TaxTidy is a general-purpose aid provided as is. It does not replace tax, legal, financial, accounting, or other professional advice.

## Start in chat

[Install TaxTidy](https://github.com/TimurMisharin/taxtidy-israel/blob/main/INSTALLATION.md), open a new chat, select **TaxTidy Israel** and paste this example. You can stop here if you only need a checklist.

```text
In a fictional 2025 case, I worked for two employers in Israel.
Which documents do I need from each one? Answer in English
and include the Hebrew names of the forms.
```

TaxTidy defaults to Hebrew. You can also ask in English, Russian or Arabic.

**Keep your records private.** Use fictional data for trials. Confirm redaction before sharing a file or excerpt. Keep passwords and codes out of chat. [Privacy notice](https://github.com/TimurMisharin/taxtidy-israel/blob/main/PRIVACY.md)

With your permission, supported apps can [find receipts and help fill a draft](https://github.com/TimurMisharin/taxtidy-israel/blob/main/README.md#email-and-drafts). Specify the mailbox, year and records for a read-only search. Sign in yourself, authorize draft changes separately and approve the exact attachments. You review, sign, transmit and submit the return.

## Install the local CLI

For PDF review, saved cases or a supported 2025 estimate, [download and verify the command-line tool](https://github.com/TimurMisharin/taxtidy-israel/blob/main/INSTALLATION.md#install-the-local-cli) for Apple Silicon Mac or x86-64 Linux. The separate download includes Python and the PDF libraries. If you're [running from source](#running-from-source), use those instructions first.

## Your first local case

Use a private home folder outside the plugin, project and active workspace. In the terminal where `taxtidy --help` works, paste this block.

```sh
umask 077
practice=$(mktemp -d "$HOME/taxtidy-practice.XXXXXXXX") &&
case_root="$(cd "$practice" && pwd -P)/case" &&
taxtidy init --case-root "$case_root" --taxpayer-id fictional-taxpayer --years 2025 --language en --synthetic &&
taxtidy summary --case-root "$case_root" &&
printf 'Saved case: %s\n' "$case_root"
```

An empty case has no estimate or proof of filing. Save the path on the last line. **Keep this terminal open** for the [fictional refund example](DEMO.md).

To reopen the case, use `resume`. In a new terminal, first set `case_root` to the saved path.

```sh
taxtidy resume --case-root "$case_root"
```

## Inspect a PDF

Save a fictional text PDF as `sample.pdf` in the practice folder, beside the `case` folder. Run this in the same terminal.

```sh
taxtidy pdf --case-root "$case_root" --input "$practice/sample.pdf" \
  --owner fictional-taxpayer --tax-year 2025 --purpose annual-employer-certificate --authorized
```

Check the year, amounts, minus signs and blank fields against the original. [Record the review](skills/taxtidy-israel/references/pdf-workflow.md) before you [import any figures](skills/taxtidy-israel/references/case-format.md).

Plugins, skills and source installs reject encrypted PDFs. Only the separate CLI bundle accepts a known password at a concealed terminal prompt. Keep passwords out of chat, commands and case files.

## OCR for scanned documents

For scans, install Tesseract and the `heb`, `eng` and `osd` language files separately. The tested setup used Tesseract 5.5.4 with the [official models](https://github.com/tesseract-ocr/tessdata_fast/tree/87416418657359cb625c412a48b6e1d6d41c29bd).

<details>
<summary>Verify the files and run OCR</summary>

Check each download against the SHA-256 value below. The models use the Apache 2.0 license.

| File | SHA-256 |
|---|---|
| heb.traineddata | 11f9e43ab227f786352a50f75c94c2e9906f1baba86d93276da19da7ce0904db |
| eng.traineddata | 7d4322bd2a7749724879683fc3912cb542f19906c83bcc1a52132556427170b2 |
| osd.traineddata | 9cf5d576fcc47564f11265841e5ca839001e7e6f38ff7f7aacf46d15a96b00ff |
| LICENSE | cfc7749b96f63bd31c3c42b5c471bf756814053e847c10f3eb003417bc523d30 |

Save a fictional scan as `scan.pdf` beside the `case` folder. Replace the two paths on the last line with the full path to Tesseract and the folder containing the models.

```sh
taxtidy pdf --case-root "$case_root" --input "$practice/scan.pdf" \
  --owner fictional-taxpayer --tax-year 2025 --purpose annual-employer-certificate --authorized \
  --tesseract /absolute/path/to/tesseract --tessdata-dir /absolute/path/to/tessdata
```

Compare the text with the scan before using any figures.

</details>

## Running from source

Skip this section if you downloaded the CLI. From the bundled `skills/taxtidy-israel` directory, activate a dedicated Python 3.15.2 or 3.12.14 environment and install the [pinned dependencies](skills/taxtidy-israel/requirements.txt).

```sh
python3 -m pip install -r requirements.txt
taxtidy_source="$PWD/scripts/taxtidy.py"
taxtidy() { python3 "$taxtidy_source" "$@"; }
taxtidy --help
```

This defines `taxtidy` for the current terminal only. Continue with [your first local case](#your-first-local-case).

## If a command stops

| Problem | Try this |
| --- | --- |
| Command not found | Add the extracted CLI folder to `PATH` in this terminal. |
| Path rejected | Use a private folder you own outside the workspace. The case folder needs mode `0700`. |
| No estimate | Check the reasons in the summary. Only supported 2025 cases can produce an estimate. |

[AGPL-3.0-only license](LICENSE) · [Third-party notices](THIRD_PARTY_NOTICES.md)
