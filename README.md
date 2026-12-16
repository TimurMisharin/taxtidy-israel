# <img src="submission/icon.png" width="36" alt=""> TaxTidy Israel

**🇬🇧 English** · [🇮🇱 עברית](README.he.md) · [🇷🇺 Русский](README.ru.md) · [🇸🇦 العربية](README.ar.md)

TaxTidy is a plugin for ChatGPT and Codex that helps you organize Israeli tax documents. Tell it what you already have. It can spot a missing form, show you which figures to compare and draft a request in Hebrew.

[💬 How to use it](#how-to-use-taxtidy) · [📦 Installation](#installation) · [📋 More examples](#more-examples) · [💻 Local tool](#local-tool)

> **Before installing or activating TaxTidy, read the [legal notice](taxtidy-israel/LICENSE-NOTICE.md).** TaxTidy is a general-purpose aid provided as is. It does not replace tax, legal, financial, accounting or other professional advice.

## How to use TaxTidy

- **In ChatGPT**, open a new chat, type `@` and select **TaxTidy Israel**.
- **In the Codex CLI**, start a new session, type `$` and select `taxtidy-israel`.

Paste this example and press Send. You don’t need any files.

```text
Suppose I changed jobs in Israel in 2025 and want a tax refund.
I have Form 106 from my new employer, but only my last payslip
from my old job. What’s missing and who should I ask?
```

**Sample reply**

> Ask your former employer’s payroll team for your 2025 **Form 106 (טופס 106)**. Compare the pay and tax withheld on the form with the year-to-date totals on your last payslip from that job. Count the wages only once.

**Then ask in the same chat**

```text
Draft a short message in Hebrew asking for that form.
Leave a blank for my name.
```

> שלום, אשמח לקבל את טופס 106 שלי לשנת 2025. תודה, ___

For your own question, include the **tax year**, **what you want to check** and **which documents you have**. Write in English, Hebrew, Russian or Arabic. You review and send any messages yourself.

## Installation

1. Open [GitHub Releases](https://github.com/TimurMisharin/taxtidy-israel/releases). Under **Assets** for version **0.1.8 or later**, download the file ending in `-openai.zip`. Keep it zipped.
2. In [ChatGPT on the web](https://chatgpt.com/plugins), choose **Plugins → Add ZIP file** and select that file. Choose **Install plugin** if prompted.
3. [Start a new chat](#how-to-use-taxtidy) and try the example above.

<details>
<summary>No release for 0.1.8 or later? Create the plugin ZIP from the project folder.</summary>

[Download the project](https://github.com/TimurMisharin/taxtidy-israel/archive/refs/heads/main.zip) and unzip it. Open `taxtidy-israel-main`. Right-click the **taxtidy-israel** folder inside and choose **Compress** or **Compress to ZIP**. Use the new `taxtidy-israel.zip` in step 2.

</details>

[No Add ZIP file option?](INSTALLATION.md#chatgpt) · [Install in Codex](INSTALLATION.md#codex) · [Other apps](INSTALLATION.md#other-apps)

## More examples

| Task | Ask TaxTidy |
| --- | --- |
| Tax coordination (תיאום מס) | I have two jobs this year. Which figures should I copy from each payslip? |
| Donations | I have a receipt and a payroll entry for the same donation. How can I check whether I already got the credit? |
| Filing status | I uploaded an attachment. What would prove I filed the return itself? |

🔒 **[Protect your privacy](PRIVACY.md).** Start with totals and labels like “Employer A”. Remove personal details from files or excerpts and confirm you’ve done so before sharing. Keep passwords and codes private. You sign in and file your own return.

## Local tool

The optional [command-line tool](INSTALLATION.md#install-the-local-cli) lets you review PDFs and save a case on your computer. It can estimate a refund or tax due for [a limited set of 2025 cases](taxtidy-israel/VERIFICATION.md). [Walk through a fictional refund](taxtidy-israel/DEMO.md).

<img src="assets/local-desk.jpg" width="520" alt="Tax forms beside a laptop running the local tool">

## Help and contributions

Maintained by [@TimurMisharin](https://github.com/TimurMisharin). [Report a problem](https://github.com/TimurMisharin/taxtidy-israel/issues) using fictional data only.

[Contributing](CONTRIBUTING.md) · [Development](DEVELOPMENT.md) · [Test results](VERIFICATION.md) · [AGPL-3.0-only](LICENSE) · [Third-party notices](THIRD_PARTY_NOTICES.md)
