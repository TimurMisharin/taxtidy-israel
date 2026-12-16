# TaxTidy Israel

[עברית](README.he.md) · [Русский](README.ru.md) · [العربية](README.ar.md)

TaxTidy helps you prepare an Israeli refund claim, annual return or payroll tax coordination request. Use the plugin to work out which documents you need. Use the optional local command-line tool to review PDFs, reconcile figures and reopen a saved case. Hebrew is the default. English, Russian and Arabic retain the official Hebrew form names.

**Before installation or activation, read the [bilingual legal notice](taxtidy-israel/LICENSE-NOTICE.md).** TaxTidy is a general-purpose aid provided as is. It does not replace tax, legal, financial, accounting or other professional advice.

![Tax paperwork beside a laptop running the local CLI](assets/local-desk.jpg)

## 🧭 Start in your agent

Install the plugin or skill for your host and open a new conversation. Begin with a year and a concrete question. [Installation and supported hosts](INSTALLATION.md)

> I worked for two employers in a fictional 2025 case. Answer in English. Which fields should I compare on their טופס 106 forms? What receipt would prove I filed?

For hosted pilots use fictional data. Every installation uses the same instructions. Share only the necessary figures and confirm redaction before file review. Retrieve your own records and handle account access, messages and filing yourself. [Privacy notice](PRIVACY.md)

## 💻 Use the CLI on your computer

The separate CLI bundle includes Python 3.15.2 and the PDF libraries. When a release lists CLI archives, choose Apple Silicon macOS or x86-64 Linux to match the machine running the command. Users of the bundle can skip installing Python and uv. Scans also need Tesseract and its Hebrew and English language data.

After adding the verified bundle to PATH, create a fictional 2025 case in a private folder outside your workspace. The summary starts with no estimate.

```sh
umask 077
practice=$(mktemp -d "$HOME/taxtidy-practice.XXXXXXXX")
case_root="$(cd "$practice" && pwd -P)/case"
taxtidy init --case-root "$case_root" --taxpayer-id fictional-taxpayer --years 2025 --language en --synthetic
taxtidy summary --case-root "$case_root"
```

The walkthrough takes you from an empty case to a fictional estimated refund of **₪5,448.80**. It shows which inputs support that figure and how to resume the case in another language. [Local setup](taxtidy-israel/SETUP.md) · [Worked example](taxtidy-israel/DEMO.md)

## 📋 What TaxTidy checks

- Build a checklist by tax year and reconcile reviewed wages, withholding, Section 46 donations, equity and reserve-duty records. A saved draft or uploaded attachment alone cannot prove filing.
- Check the registered spouse, existing family file and official year-specific instructions before choosing between a joint return and separate spouse submissions. A joint return can allow a separate tax calculation. Unverified routes stay unresolved.
- Run supported **2025 estimates**, PDF inspection and Hebrew/English OCR with a compatible private local runtime. The calculator reports missing or conflicting evidence and suppresses stale estimates. Review source figures by hand before relying on them.

[Verification results](VERIFICATION.md) · [Development and releases](DEVELOPMENT.md)

Report software issues with fictional data only. [GitHub Issues](https://github.com/TimurMisharin/taxtidy-israel/issues)

[AGPL-3.0-only](LICENSE) · [Third-party notices](THIRD_PARTY_NOTICES.md)
