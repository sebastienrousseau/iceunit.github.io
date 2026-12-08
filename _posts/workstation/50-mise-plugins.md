---
title: "Mise Plugins | CachyOS on MacBook Air 2020"
description: "50-mise-plugins.sh installs mise and registers local plugins for AI CLI tools, for reproducible, version-pinned tooling across machines."
keywords: "Mise Plugins, CachyOS, MacBook Air 2020, T2"
author: "Sebastien Rousseau"
date: "2026-12-08"
layout: "workstation"
language: "en-GB"
hreflang: "en"
locale: "en_GB"
url: "https://iceunit.com/workstation/50-mise-plugins/"
permalink: "https://iceunit.com/workstation/50-mise-plugins/"
name: "CachyOS on MacBook Air 2020"
short_name: "iceunit"
schema: "page"
schema_type: "WebPage"
changefreq: "monthly"
headline: "Mise Plugins"
item_pub_date: "Tue, 08 Dec 2026 08:00:00 +0000"
last_build_date: "Tue, 08 Dec 2026 08:00:00 +0000"
robots: "index, follow"
eyebrow: "Workstation"
section: "Workstation"
section_href: "/workstation/overview/"
prev_href: "/workstation/40-dotfiles-link/"
prev_label: "40 · Dotfiles Link"
next_href: "/changelog/"
next_label: "Changelog"
---
**Status: Optional**

The `50-mise-plugins.sh` script installs [mise](https://mise.jdx.dev/) and registers local plugins for AI CLI tools. This enables reproducible, version-pinned tool management across machines.

## Managed Tools

| Plugin | Tool | Distribution |
|---|---|---|
| `ollama` | [Ollama](https://ollama.com/) | Binary from GitHub releases |
| `claude-code` | [Claude Code](https://claude.com/product/claude-code) | Native binary from release channel |
| `droid-factory` | [Droid (Factory AI)](https://factory.com/) | Platform binary from Factory CDN |

## Features

- Installs mise via pacman if not already present
- Registers all local plugins from `mise-plugins/`
- Installs latest versions of each tool via mise
- Cross-platform architecture detection (x86_64/aarch64, Linux/macOS)
- WSL browser auth detection with `xdg-utils` hint
- Supports `--dry-run` for safe previewing

## Running

```bash
bash workstation/50-mise-plugins.sh            # Install mise + all AI tools
bash workstation/50-mise-plugins.sh --dry-run   # Preview without changes
```

## Architecture Detection

Each plugin detects your platform and CPU architecture automatically:

| Plugin | Linux x86_64 | Linux aarch64 | macOS |
|---|---|---|---|
| ollama | `ollama-linux-amd64.tgz` | `ollama-linux-arm64.tgz` | `Ollama-darwin.zip` |
| claude-code | `claude-linux-x64-*.tar.gz` | `claude-linux-arm64-*.tar.gz` | `claude-darwin-*` |
| droid-factory | `droid` (linux) | `droid` (linux) | `droid` (macos) |

## WSL Users

When running under WSL, the script detects Microsoft's kernel and reminds you to install browser auth prerequisites:

```bash
sudo pacman -S --needed xdg-utils
# For WSL browser forwarding, also install wslu from AUR
```

Set `BROWSER=wslview` in your shell profile so Claude Code and Droid can open your Windows browser for OAuth flows.

## Adding More Plugins

Create a directory under `mise-plugins/` with the standard structure:

```
mise-plugins/<tool>/bin/
├── list-all    # Output space-separated versions (oldest first)
├── download    # Download archive to $ASDF_DOWNLOAD_PATH
└── install     # Extract to $ASDF_INSTALL_PATH/bin/
```

Then add a `register_and_install <tool>` call in `workstation/50-mise-plugins.sh`.

<div class="callout callout-tip" role="note">

**Source**

View the full source on [GitHub](https://github.com/sebastienrousseau/iceunit/blob/main/workstation/50-mise-plugins.sh).

</div>

<p class="verified-on"><span class="verified-icon" aria-hidden="true">✓</span> Verified on <time datetime="2026-04-01">1 April 2026</time> · MacBook Air 2020 · CachyOS 6.19.x-cachyos</p>
