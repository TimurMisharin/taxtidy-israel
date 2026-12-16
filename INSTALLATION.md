# Install and use TaxTidy Israel

**Before installation or activation, read the [bilingual legal notice](taxtidy-israel/LICENSE-NOTICE.md).** TaxTidy is a general-purpose aid provided as is. It does not replace tax, legal, financial, accounting, or other professional advice. Keep the [license](LICENSE) and [third-party notices](THIRD_PARTY_NOTICES.md) with redistributed copies.

## 🧭 Choose what to install

The repository catalog and all four plugin or skill ZIPs use the same instructions and calculation rules. The taxpayer handles account access, messages and filing. Use fictional examples in hosted pilots. Otherwise confirm redaction before a financial file is read. Only the separate CLI tarball can open an encrypted PDF in your terminal.

For a checklist or a conversation, install a plugin or skill in your agent. For shell commands on a private machine, install the separate CLI tarball. You can use the CLI by itself or alongside a local agent with permission to run it. A hosted chat cannot discover software on your laptop merely because you installed the plugin.

![The plugin suggests employer forms and donation receipts. The private CLI shows the fictional case’s 5,448.80 ILS estimate and filing_ready set to false.](assets/chat-and-cli.png)

| Package | Intended use |
| --- | --- |
| Local CLI tarball | Ready-to-run shell tool for the matching OS and CPU. Includes the interpreter, PDF dependencies, scripts and rule data. |
| Agent Plugin ZIP | Codex/ChatGPT repository catalog or a host that accepts the Agent Plugin format. The extracted plugin root contains `plugin.json` and `skills/taxtidy-israel/`. |
| OpenAI public ZIP | OpenAI directory submission and the proposed private Perplexity Computer plugin pilot. The wrapped plugin includes OpenAI listing metadata and the public-use policy. |
| Local standalone skill ZIP | Direct folder installation in coding agents. Extract the single `taxtidy-israel/` folder, which contains `SKILL.md`, Python source scripts and local setup. |
| Hosted standalone skill ZIP | Claude.ai upload or another compatible hosted pilot. The skill uses the public-use policy, includes the privacy notice and rejects encrypted PDFs. |

Use the ZIP and its matching SHA-256 sidecar from a reviewed [GitHub release](https://github.com/TimurMisharin/taxtidy-israel/releases) that lists the intended package. To try an unreleased build, follow the [development commands](DEVELOPMENT.md). On macOS, run `shasum -a 256 -c <package>.sha256` from the download directory. GitHub's generated source archives contain the development tree.

## Install the local CLI

Run `uname -sm` in the shell that will run TaxTidy. If an agent runs in a Linux sandbox on your Mac, check inside that sandbox.

| Shell reports | Download from the same release as your plugin |
| --- | --- |
| `Darwin arm64` | `taxtidy-<version>-macos-arm64.tar.gz` and its `.sha256` file |
| `Linux x86_64` | `taxtidy-<version>-linux-x86_64.tar.gz` and its `.sha256` file |
| Something else | The current builder has no target for this platform. Follow the chat workflow or use a compatible private machine. |

Check the asset list for the version you want. If its CLI tarball is absent, use the plugin for guidance, or build the CLI on a supported machine. [Release assets](https://github.com/TimurMisharin/taxtidy-israel/releases) · [Build instructions](DEVELOPMENT.md#build-the-local-cli-bundle)

Save the archive and checksum side by side. In that directory, set `archive` to the exact downloaded filename. The following example uses the macOS naming convention. On Linux, use the Linux filename and replace `shasum -a 256 -c` with `sha256sum -c`. Extraction runs only after checksum verification succeeds and only for a fresh installation directory.

```sh
archive='taxtidy-0.1.8-macos-arm64.tar.gz'  # use the filename from your release
bundle_dir="$HOME/.local/opt/${archive%.tar.gz}"
mkdir -p "$HOME/.local/opt" &&
  test ! -e "$bundle_dir" &&
  shasum -a 256 -c "$archive.sha256" &&
  tar -xzf "$archive" -C "$HOME/.local/opt" &&
  "$bundle_dir/taxtidy" --help
```

After the help screen appears, run the following in the same shell. This sets PATH for the current session. For future terminals, add the same export with the actual versioned directory to your shell profile. Keep the launcher, `runtime/` and `skills/` together.

```sh
export PATH="$bundle_dir:$PATH"
taxtidy init --help
```

A case with no documents is enough to try the tool. Follow the [first local case](taxtidy-israel/SETUP.md#your-first-local-case) or run the [worked refund example](taxtidy-israel/DEMO.md). For a scanned form, complete the [OCR setup](taxtidy-israel/SETUP.md#ocr-for-scanned-documents).

## Local host routes

Copy the entire extracted standalone folder into the chosen skill directory. A project path is relative to the project root. Enable only the route you are testing to avoid duplicate discovery. Reload the host and select or explicitly invoke the installed skill. Verification details and outstanding pilot results are in [Verification](VERIFICATION.md).

| Host | Installation route |
| --- | --- |
| Codex | Standalone folder in `.agents/skills/`. For the separate catalog route run `codex plugin marketplace add TimurMisharin/taxtidy-israel --ref <reviewed-tag>` and `codex plugin add taxtidy-israel@taxtidy-israel`. [Skill docs](https://learn.chatgpt.com/docs/build-skills) |
| Cursor desktop | Standalone folder in `.cursor/skills/` or `.agents/skills/`. For the plugin pilot, import the Agent Plugin from disk or copy its extracted root into `~/.cursor/plugins/local/taxtidy-israel`, where allowed. Reload and inspect **Customize**. Cloud Agents need a separate test. [Plugins](https://cursor.com/docs/plugins) · [Skills](https://cursor.com/docs/skills) |
| Claude Code | Standalone folder in `.claude/skills/`. For a session-only plugin pilot, pass the extracted Agent Plugin root to `claude --plugin-dir <plugin-root>`. Claude Code loaded its default skill directory in the pilot. Its native manifest validator requires Claude-specific metadata for native distribution. [Skills](https://code.claude.com/docs/en/skills) |
| Grok Build | Standalone folder in `.grok/skills/` or `~/.grok/skills/`. Check discovery in `/skills`. [Skill docs](https://docs.x.ai/build/features/skills-plugins-marketplaces) |
| VS Code with Copilot | Standalone folder in `.github/skills/`. [Skill docs](https://code.visualstudio.com/docs/agent-customization/agent-skills) |
| OpenCode | Standalone folder in `.opencode/skills/`. [Skill docs](https://opencode.ai/docs/skills/) |
| Cline | Standalone folder in `.cline/skills/`. [Skill docs](https://docs.cline.bot/customization/skills) |

Google Antigravity CLI and Devin Local remain candidates for standalone discovery. Consult their [Antigravity migration guide](https://antigravity.google/docs/cli/gcli-migration) and [Devin Local customization guide](https://docs.devin.ai/desktop/devin-local/customizations) before piloting.

The local bundle supplies Python 3.15.2 and the PDF libraries. Cases need single-user POSIX storage. Scanned pages additionally need Tesseract 5.5.4 and the pinned `heb`, `eng` and `osd` models. Keep cases and output outside the installed skill, enclosing checkout and active workspace. Review what the host can see and retain before exposing real case data. Where host execution is unavailable, follow the checklists in the host and run the CLI manually on a compatible private machine. [Local setup](taxtidy-israel/SETUP.md)

## Hosted and ChatGPT routes

Use fictional inputs in every hosted pilot. Later use requires affirmative redaction confirmation and only the minimum necessary data. Any PDF must be unencrypted. The taxpayer retrieves records, operates authenticated accounts, sends messages and files. [Privacy notice](PRIVACY.md)

| Host | Pilot or installation route |
| --- | --- |
| Claude.ai | Enable code execution and file creation. Upload the hosted standalone ZIP in **Customize → Skills** and check the enabled skill and a bundled reference. [Custom skills](https://support.claude.com/en/articles/12512198-how-to-create-custom-skills) |
| Perplexity Computer | Privately try the public wrapper under **Plugins → Add custom → Upload plugin or skill** when your plan and workspace permit. The documentation expects a root or recognized manifest location, so verify whether the enclosing folder is accepted. The standalone fallback requires `SKILL.md` at the ZIP root and is conditional on the wrapped pilot. [Plugin upload](https://www.perplexity.ai/help-center/en/articles/2026100802-create-or-upload-a-custom-plugin) · [Standalone intake](https://www.perplexity.ai/help-center/en/articles/13914413-how-to-use-computer-skills) |
| Grok web, iOS and Android | Use the host's custom skill editor with public instructions and a supported attachment. Check each surface separately for reference access before making claims about the guidance pilot. [Grok Skills](https://x.ai/news/grok-skills) |
| ChatGPT | Where available, register the repository marketplace with the Codex CLI command above, restart ChatGPT desktop and install from **Plugins**. A workspace administrator can import the GitHub repository through **Admin → Plugins → Add → Import marketplace**. Enter the repository URL and leave the path empty. For public directory distribution, use the vetted OpenAI ZIP and the separate directory review. [Workspace import](https://learn.chatgpt.com/docs/enterprise/plugin-management) · [Directory submission](https://developers.openai.com/plugins/deploy/submission) |

Start a new session with a synthetic tax year and goal. Ask the host to use TaxTidy, read its bundled routing reference, and explain what facts a fictional married taxpayer would need to verify before considering separate submissions. Continue in Russian or English and ask it to preserve the Hebrew form and portal labels. If it cannot browse, it should identify the official year-specific publication the taxpayer needs.

## Upgrade, rollback and support

Check the installed version in a fresh conversation. Ask “Using TaxTidy, report the version in the installed skill heading and whether you can access my mailbox.” Version 0.1.8 identifies itself in the heading and leaves account access to you. An older or missing version needs a check against the installed package. A GitHub update cannot refresh a previously imported copy by itself.

For a manual upgrade, replace the entire installed folder with a clean extraction. Enable one installation at a time. Match the CLI and plugin versions and check the same fictional example before resuming a saved case.

1. For the local CLI, extract the new verified bundle beside the previous one. Switch PATH to the version you intend to test and run `command -v taxtidy` to confirm the selection. Keep private cases outside both installations. For an agent package, verify the new ZIP and keep the previous verified artifact and checksum. Record the installed route and tested version.
2. Copy an existing synthetic schema-v1 case to a private test location, retaining restrictive permissions and all related files. Preserve the original case.
3. Apply the new install in a clean session and resume against one copy. Check the revision, estimate freshness and filing evidence. Switch back to the previous artifact and repeat on a checkpoint copy before replacing a real install.
4. If the old build cannot load an updated copy, keep the original checkpoint with its original verified version.

Use [GitHub Issues](https://github.com/TimurMisharin/taxtidy-israel/issues) for software support. Include the host and version, package checksum, install route, exact error and a fictional reproduction.
