---
title: "AI Dev Workstation | CachyOS on MacBook Air 2020"
description: "00-ai-dev-workstation.sh provisions an AI development environment on CachyOS, including Neovim, Docker, Podman, and Ollama."
keywords: "AI Dev Workstation, CachyOS, MacBook Air 2020, T2"
author: "Sebastien Rousseau"
date: "2026-12-08"
layout: "workstation"
language: "en-GB"
hreflang: "en"
locale: "en_GB"
url: "https://iceunit.com/workstation/00-ai-dev-workstation/"
permalink: "https://iceunit.com/workstation/00-ai-dev-workstation/"
name: "CachyOS on MacBook Air 2020"
short_name: "iceunit"
schema: "page"
schema_type: "WebPage"
changefreq: "monthly"
headline: "AI Dev Workstation"
item_pub_date: "Tue, 08 Dec 2026 08:00:00 +0000"
last_build_date: "Tue, 08 Dec 2026 08:00:00 +0000"
robots: "index, follow"
eyebrow: "Workstation"
section: "Workstation"
section_href: "/workstation/overview/"
prev_href: "/workstation/05-desktop-base/"
prev_label: "05 · Desktop Base"
next_href: "/workstation/10-gnome-productivity/"
next_label: "10 · GNOME Speed"
---
**Status: Optional**

The `00-ai-dev-workstation.sh` script provisions an AI development environment. It focuses on performance, modern tooling, and native integration with CachyOS.

## Packages Installed

| Category | Packages |
|----------|----------|
| Build Tools | `base-devel`, `cmake`, `ninja`, `gcc`, `clang`, `mold` |
| CLI Utilities | `ripgrep`, `fd`, `fzf`, `bat`, `eza`, `jq`, `yq` |
| Terminal | `neovim`, `tmux`, `zoxide`, `atuin`, `direnv`, `starship` |
| Containers | `podman`, `podman-compose` (Docker attempted with conflict fallback) |
| Language Runtimes | `python`, `python-pip`, `python-pipx`, `nodejs`, `npm`, `go`, `rust` |
| AI/LLM | `ollama` |
| Git | `lazygit`, `github-cli` |

All packages are installed via `pacman --needed --noconfirm`, so re-running the script is safe and skips anything already present.

## Python Tools (via pipx)

After base packages are installed the script uses `pipx` to set up isolated Python CLI tools:

- **aider-chat** — AI pair-programming assistant that works with local and remote models.
- **llm** — command-line interface for interacting with large language models.

## Node.js Globals (via npm)

The following are installed globally through `npm`:

- **typescript** — TypeScript compiler.
- **eslint** — JavaScript/TypeScript linter.
- **prettier** — opinionated code formatter.

## Container Runtime

The script attempts to install Docker first. If Docker's packages conflict with existing Podman files (a common situation on CachyOS), the script catches the error and falls back gracefully to Podman with socket activation. This means `docker` CLI commands continue to work transparently through the Podman compatibility socket.

## Running

```bash
# Usually run as part of the main installer
sudo make install

# Or run individually
sudo bash workstation/00-ai-dev-workstation.sh
```

## Resilience

The script is idempotent and system-aware. It uses `--needed` to skip already-installed packages and handles file conflicts automatically.

<div class="callout callout-tip" role="note">

**Source**

View the full source on [GitHub](https://github.com/sebastienrousseau/iceunit/blob/main/workstation/00-ai-dev-workstation.sh).

</div>

<p class="verified-on"><span class="verified-icon" aria-hidden="true">✓</span> Verified on <time datetime="2026-04-01">1 April 2026</time> · MacBook Air 2020 · CachyOS 6.19.x-cachyos</p>
