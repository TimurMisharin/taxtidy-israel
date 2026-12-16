# Use TaxTidy Israel in chat

**Before installation or activation, read the [bilingual legal notice](../taxtidy-israel/LICENSE-NOTICE.md).** TaxTidy is a general-purpose aid provided as is. It does not replace tax, legal, financial, accounting, or other professional advice.

[Install the plugin](https://github.com/TimurMisharin/taxtidy-israel/blob/main/INSTALLATION.md), open a new chat and select **TaxTidy Israel**. Try this example without attaching files.

```text
In a fictional 2025 case, I worked for two employers in Israel.
Which documents do I need from each one? Answer in English
and include the Hebrew names of the forms.
```

Hebrew is the default. You can also ask in English, Russian or Arabic. Follow up with a question about a missing form or ask for a draft message to payroll.

## What to share

- Use fictional data in hosted trials. For your own case, start with totals and labels like “Employer A”.
- Before sharing a file or excerpt in chat, remove personal details, including account numbers, signatures, barcodes, hidden text and metadata. Confirm that you’ve done so. The plugin accepts only unencrypted PDFs.
- Keep original documents, passwords and sign-in codes out of chat. Verify filing decisions with the Israeli Tax Authority or a qualified professional.

## Optional email and browser access

If your app supports [email search and draft preparation](https://github.com/TimurMisharin/taxtidy-israel/blob/main/README.md#email-and-drafts), specify the mailbox, year and records for a read-only search. Sign in yourself, authorize draft edits separately and approve the exact attachments. You review, sign, transmit and submit the return.

## Optional local tools

Chat works on its own. For PDF review and limited 2025 estimates, use a private, single-user Mac or Linux environment. Store cases outside the plugin, project and active workspace. The [desktop CLI](https://github.com/TimurMisharin/taxtidy-israel/blob/main/INSTALLATION.md#install-the-local-cli) is a separate download.

<details>
<summary>Run the included Python files</summary>

From the bundled `skills/taxtidy-israel` directory, activate an isolated Python 3.15.2 or 3.12.14 environment and install the [pinned dependencies](../taxtidy-israel/skills/taxtidy-israel/requirements.txt).

```sh
python3 -m pip install -r requirements.txt
python3 scripts/taxtidy.py --help
```

For scans, install Tesseract 5.5.4 with the official `heb`, `eng` and `osd` models. [Case format](../taxtidy-israel/skills/taxtidy-israel/references/case-format.md) · [PDF review](../taxtidy-israel/skills/taxtidy-israel/references/pdf-workflow.md)

</details>

[Privacy](../PRIVACY.md) · [AGPL-3.0-only license](../taxtidy-israel/LICENSE) · [Third-party notices](../taxtidy-israel/THIRD_PARTY_NOTICES.md) · [Report an issue with fictional data](https://github.com/TimurMisharin/taxtidy-israel/issues)
