# Install TaxTidy Israel

[ChatGPT](#chatgpt) · [Codex](#codex) · [Email and browser](#optional-email-and-browser-access) · [Other apps](#other-apps) · [Local tool](#install-the-local-cli)

**Before installation or activation, read the [bilingual legal notice](taxtidy-israel/LICENSE-NOTICE.md).** TaxTidy is a general-purpose aid provided as is. It does not replace tax, legal, financial, accounting, or other professional advice. Keep the [license](LICENSE) and [third-party notices](THIRD_PARTY_NOTICES.md) with redistributed copies.

## ChatGPT

**Already installed?** Open a new chat, type `@` and choose **TaxTidy Israel**. [Try the example](README.md#how-to-use-taxtidy).

**Choose one way to get the plugin ZIP**

- **From a release** — Open [GitHub Releases](https://github.com/TimurMisharin/taxtidy-israel/releases). Under **Assets** for version **0.1.8 or later**, download the file ending in `-openai.zip`. Keep it zipped.
- **If that ZIP isn’t available yet** — [Download the project](https://github.com/TimurMisharin/taxtidy-israel/archive/refs/heads/main.zip) and extract it. Open `taxtidy-israel-main`. Right-click the **taxtidy-israel** folder inside. On [Mac](https://support.apple.com/guide/mac-help/zip-and-unzip-files-and-folders-on-mac-mchlp2528/mac), choose **Compress**. On [Windows](https://support.microsoft.com/en-gb/windows/experience/storage-filemanagement/zip-and-unzip-files), choose **Compress to ZIP** or **Send to → Compressed (zipped) folder**. Use the new `taxtidy-israel.zip`.

**Install and try it**

1. In [ChatGPT on the web](https://chatgpt.com/plugins), choose **Plugins → Add ZIP file** and select the plugin ZIP. Choose **Install plugin** if prompted.
2. Open a new chat, type `@`, choose **TaxTidy Israel** and send this question.

```text
For a fictional 2025 Israeli tax return, I saved a draft
and uploaded a document. What would prove that I filed?
```

Look for an explanation of which acknowledgment matches the return, year and version. A saved draft or an uploaded attachment alone doesn’t prove filing.

**No Add ZIP file?** Check [OpenAI’s upload options](https://help.openai.com/en/articles/20001256-plugins-in-chatgpt). In a managed workspace, ask your administrator to [import the GitHub marketplace](https://learn.chatgpt.com/docs/enterprise/plugin-management) from `https://github.com/TimurMisharin/taxtidy-israel`. You can still try the example in a normal chat for general guidance without installing TaxTidy.

**Privacy.** Use fictional data for trials. Confirm redaction before sharing files in chat. Keep passwords, codes and personal identifiers private. [What to remove](PRIVACY.md)

## Optional email and browser access

TaxTidy uses tools your app already provides. Installing the plugin grants no account access. If your app blocks a step, ask for instructions and do it yourself.

1. Connect the mailbox you want to search. In ChatGPT, see [connected apps](https://help.openai.com/en/articles/20001494-connecting-and-managing-app-accounts-in-chatgpt). Specify the tax year and document type. Search is read-only. Say whether TaxTidy may inspect matching attachments.
2. For help with a return, sign in to the [Israel Tax Authority](https://secapp.taxes.gov.il/taxes-login/login/general) yourself in a supported interactive browser. Open the correct draft. Ask TaxTidy to fill verified fields and approve the exact files before upload. The site may save changes as you go.
3. Review the totals, warnings and attachments. **You sign, transmit and submit the return yourself.** Keep the official acknowledgment.

[Copy the example requests](README.md#email-and-drafts)

## Codex

With Git and a current Codex CLI, paste this block into Terminal on macOS or Linux. On a Mac it also checks for the CLI bundled with ChatGPT Desktop.

```sh
(
  if ! command -v codex >/dev/null 2>&1; then
    PATH="/Applications/ChatGPT.app/Contents/Resources/codex-cli/bin:$PATH"
  fi
  codex plugin marketplace add TimurMisharin/taxtidy-israel --ref main &&
  codex plugin add taxtidy-israel@taxtidy-israel &&
  codex plugin list --marketplace taxtidy-israel
)
```

Look for **installed, enabled**. Open a new session and type `$` to select `taxtidy-israel`. Try the question above. [Codex help](https://learn.chatgpt.com/docs/build-skills)

## Other apps

[GitHub Releases](https://github.com/TimurMisharin/taxtidy-israel/releases) lists packaged downloads. Choose **0.1.8 or newer** for the shared privacy rules and calculation fixes. If this version isn’t listed yet, use the ChatGPT or Codex steps above. [See what’s been tested](VERIFICATION.md).

<details>
<summary>Claude, Cursor, Copilot, Grok, Perplexity and other apps</summary>

For local apps, extract the ZIP ending in `-skill-local.zip`. Copy the whole `taxtidy-israel` folder into the location below, relative to your project. Restart the app and select the skill.

| App | Where to put the folder |
| --- | --- |
| [Claude Code](https://code.claude.com/docs/en/skills) | `.claude/skills/` |
| [Cursor](https://cursor.com/docs/skills) | `.cursor/skills/` or `.agents/skills/` |
| [VS Code with Copilot](https://code.visualstudio.com/docs/agent-customization/agent-skills) | `.github/skills/` |
| [Grok Build](https://docs.x.ai/build/features/skills-plugins-marketplaces) | `.grok/skills/` |
| [OpenCode](https://opencode.ai/docs/skills/) | `.opencode/skills/` |
| [Cline](https://docs.cline.bot/customization/skills) | `.cline/skills/` |

These options depend on your app and workspace. Test them with fictional examples.

- [Claude.ai](https://support.claude.com/en/articles/12512198-how-to-create-custom-skills) — Enable code execution and file creation. Upload the ZIP ending in `-skill-hosted.zip` under **Customize → Skills**.
- [Perplexity Computer](https://www.perplexity.ai/help-center/en/articles/2026100802-create-or-upload-a-custom-plugin) — Try the plugin ending in `-openai.zip` under **Plugins → Add custom**. The [skill importer](https://www.perplexity.ai/help-center/en/articles/13914413-how-to-use-computer-skills) expects a different layout.
- [Grok web and mobile](https://x.ai/news/grok-skills) — Check whether your account supports custom skills with attachments.
- [Cursor](https://cursor.com/docs/plugins) can also import the extracted Agent Plugin where supported. For a single Claude Code session, run `claude --plugin-dir <plugin-root>` with the extracted folder. [Antigravity](https://antigravity.google/docs/cli/gcli-migration) and [Devin](https://docs.devin.ai/desktop/devin-local/customizations) remain untested.

</details>

## Install the local CLI

Use this separate command-line tool to review PDFs, save cases or run a [supported 2025 estimate](taxtidy-israel/VERIFICATION.md) on your computer. A ChatGPT upload won’t install it.

![The plugin suggests employer forms and donation receipts. The private CLI shows the fictional case’s 5,448.80 ILS estimate and filing_ready set to false.](assets/chat-and-cli.png)

<details>
<summary>Apple Silicon Mac and x86-64 Linux</summary>

1. Choose the same version as your plugin, starting with 0.1.8. If [Releases](https://github.com/TimurMisharin/taxtidy-israel/releases) has no matching CLI, [build it from source](DEVELOPMENT.md#build-the-local-cli-bundle) and open Terminal in `dist/`. Otherwise download the `macos-arm64.tar.gz` or `linux-x86_64.tar.gz` file and its matching `.sha256` file. Open Terminal in that download folder.
2. For a newer version, change both version numbers below. On Linux without `shasum`, replace `shasum -a 256 -c` with `sha256sum -c`.
3. Paste the block. It checks the download and avoids overwriting an existing installation.

```sh
case "$(uname -sm)" in
  "Darwin arm64") archive=taxtidy-0.1.8-macos-arm64.tar.gz ;;
  "Linux x86_64") archive=taxtidy-0.1.8-linux-x86_64.tar.gz ;;
  *) archive='' ;;
esac
bundle_dir="$HOME/.local/opt/${archive%.tar.gz}"
test -n "$archive" &&
  test ! -e "$bundle_dir" &&
  shasum -a 256 -c "$archive.sha256" &&
  mkdir -p "$HOME/.local/opt" &&
  tar -xzf "$archive" -C "$HOME/.local/opt" &&
  export PATH="$bundle_dir:$PATH" &&
  taxtidy --help
```

When you see help text, keep this terminal open and [create a practice case](taxtidy-israel/SETUP.md#your-first-local-case). For later sessions, add the extracted folder to your PATH. Keep the launcher, runtime and skills together. [Scan setup](taxtidy-israel/SETUP.md#ocr-for-scanned-documents) · [Worked example](taxtidy-israel/DEMO.md)

</details>

## Updates and help

Imported ZIPs are independent copies. Check the version in a fresh chat after updating. For manual installs, replace the entire folder and enable only one copy. Keep the previous package and try a copy of a fictional case before switching. Store cases in a private folder outside the project.

[Report a problem](https://github.com/TimurMisharin/taxtidy-israel/issues) with the app, version, installation method and a fictional example. Leave out personal details and tax documents.
