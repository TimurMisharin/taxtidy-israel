# TaxTidy Israel public setup

**Before installation or activation, read the [bilingual legal notice](../taxtidy-israel/LICENSE-NOTICE.md).** TaxTidy is a general-purpose aid provided as is. It does not replace tax, legal, financial, accounting, or other professional advice. See the [privacy notice](../PRIVACY.md), [AGPL-3.0-only license](../taxtidy-israel/LICENSE) and [third-party notices](../taxtidy-israel/THIRD_PARTY_NOTICES.md).

## Start with a year and a goal

Ask “What documents should a fictional taxpayer gather to review their 2025 Israeli taxes?” Hebrew is the default. You can ask for English, Russian or Arabic. Keep official Hebrew labels alongside translations.

Use fictional data in hosted pilots. In later authorized use, share manually extracted totals and aliases first. Share the minimum financial excerpt or file only after removing identifiers, account numbers, signatures, barcodes and other unrelated details, including underlying PDF text and metadata. Affirm that you have redacted the material before asking TaxTidy to process it. Any PDF must be unencrypted. Keep original documents and credentials private.

The taxpayer retrieves records, handles authenticated accounts, sends messages and files through official channels. The assistant can explain public criteria and prepare checklists and drafts. Case-specific filing decisions require verification with the Israeli Tax Authority or a qualified professional.

## Optional private execution

The hosted plugin works through chat. Begin with a fictional example.

> Two fictional employers supplied annual certificates for 2025. Which totals should I compare, and what receipt proves filing? Keep the Hebrew form names in your answer.

If your host provides a compatible private, single-user POSIX executor, the public package includes Python source tools for that profile. Prepare an isolated Python 3.15.2 or 3.12.14 environment with the [pinned requirements](../taxtidy-israel/skills/taxtidy-israel/requirements.txt). From the bundled `skills/taxtidy-israel` directory, run `python3 scripts/taxtidy.py --help`. Keep aliases, inputs and output outside the installed skill, its checkout and the active workspace. For scans, provide Tesseract 5.5.4 and the official `heb`, `eng` and `osd` models. [Case format](../taxtidy-israel/skills/taxtidy-israel/references/case-format.md) · [PDF review](../taxtidy-israel/skills/taxtidy-israel/references/pdf-workflow.md)

The downloadable desktop CLI is a separate private-local distribution. Installing a hosted ZIP does not install that runtime. Where private execution is unavailable, use chat to build the checklist and reconcile reviewed, redacted figures manually.

Use fictional examples when reporting a software issue. [TaxTidy Israel GitHub Issues](https://github.com/TimurMisharin/taxtidy-israel/issues)
