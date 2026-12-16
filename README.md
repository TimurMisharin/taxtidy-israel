# TaxTidy Israel

[עברית](README.he.md) · [Русский](README.ru.md) · [العربية](README.ar.md)

TaxTidy helps you find out which documents you need for an Israeli tax refund, annual return or tax coordination (תיאום מס). Ask in English, Hebrew, Russian or Arabic.

**Before installation or activation, read the [bilingual legal notice](taxtidy-israel/LICENSE-NOTICE.md).** TaxTidy is a general-purpose aid provided as is. It does not replace tax, legal, financial, accounting or other professional advice.

## Install in ChatGPT

1. [Download TaxTidy](https://github.com/TimurMisharin/taxtidy-israel/archive/refs/heads/main.zip) and unzip it.
2. Open `taxtidy-israel-main`. Right-click the **taxtidy-israel** folder inside and choose **Compress** or **Compress to ZIP**.
3. In [ChatGPT on the web](https://chatgpt.com/plugins), choose **Plugins → Add ZIP file**. Select the new `taxtidy-israel.zip`.

Already installed? [Skip to the example](#try-it). If **Add ZIP file** is missing, see [other options](INSTALLATION.md#chatgpt).

## Try it

Open a new chat, type `@`, choose **TaxTidy Israel** and paste this example. No files needed.

```text
In this example, I worked for two employers in Israel in 2025.
Which documents should I ask each employer for?
Give me a short checklist in English with the Hebrew form names.
```

You should see **טופס 106** for each employer. Then ask a follow-up.

```text
How do I compare each Form 106 with the last payslip
without counting the same wages twice?
```

**Keep your records private.** Use fictional details to try it. Remove personal information before sharing any figures or files and confirm you’ve done so. You sign in to your accounts and file your own return. [Privacy](PRIVACY.md)

![Tax paperwork beside a laptop running the local CLI](assets/local-desk.jpg)

### On your computer

The optional [local tool](INSTALLATION.md#install-the-local-cli) can review PDFs and estimate a refund or balance due for [supported 2025 cases](taxtidy-israel/VERIFICATION.md). [Try a fictional case](taxtidy-israel/DEMO.md).

[Codex and other apps](INSTALLATION.md) · [Test results](VERIFICATION.md) · [Development](DEVELOPMENT.md) · [Report a bug with fictional data](https://github.com/TimurMisharin/taxtidy-israel/issues)

[AGPL-3.0-only](LICENSE) · [Third-party notices](THIRD_PARTY_NOTICES.md)
