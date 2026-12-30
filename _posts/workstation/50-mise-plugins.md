---
title: "Mise Plugins | CachyOS on MacBook Air 2020"
description: "50-mise-plugins.sh installs mise and registers local plugins for AI CLI tools, for reproducible, version-pinned tooling across machines."
keywords: "Mise Plugins, CachyOS, MacBook Air 2020, T2"
date: "2026-12-08"
layout: "doc"
language: "en-GB"
locale: "en_GB"
url: "https://iceunit.com/workstation/50-mise-plugins/"
permalink: "https://iceunit.com/workstation/50-mise-plugins/"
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
name: "CachyOS on MacBook Air 2020"
short_name: "iceunit"
author: "Sebastien Rousseau"
hreflang: "en"
brand_label: "CachyOS · MacBook Air 2020"
site_description: "Complete guide to installing and optimising CachyOS on the 2020 Intel MacBook Air (MacBookAir9,1) with T2 chip support."
logo: "https://cloudcdn.pro/iceunit/v1/logos/iceunit-0.0.3.svg"
favicon: "https://cloudcdn.pro/iceunit/v1/favicons/favicon-0.0.3.svg"
icon_apple: "https://cloudcdn.pro/iceunit/v1/logos/iceunit-0.0.3.png"
img_origin: "https://cloudcdn.pro"
og_image: "https://cloudcdn.pro/iceunit/v1/images/og-image-0.0.3.png"
og_image_width: "1200"
og_image_height: "630"
og_image_alt: "CachyOS on MacBook Air 2020, installation and optimisation guide"
org_type: "Person"
org_name: "Sebastien Rousseau"
org_url: "https://sebastienrousseau.com/"
copyright_year: "2026"
licence_note: "Dual-licensed Apache-2.0 or MIT."
footer_note: "Field-tested scripts and configuration for installing and optimising CachyOS on the 2020 Intel MacBook Air (MacBookAir9,1) with the Apple T2 chip."
nav_1_label: "Guide"
nav_1_url: "/guide/introduction/"
nav_1_section: "/guide/"
nav_2_label: "Scripts"
nav_2_url: "/scripts/overview/"
nav_2_section: "/scripts/"
nav_3_label: "Workstation"
nav_3_url: "/workstation/overview/"
nav_3_section: "/workstation/"
nav_4_label: "Changelog"
nav_4_url: "/changelog/"
nav_4_section: "/changelog/"
nav_5_label: "GitHub"
nav_5_url: "https://github.com/sebastienrousseau/iceunit"
nav_5_section: ""
foot_a_title: "Documentation"
foot_a_1_label: "Guide"
foot_a_1_url: "/guide/introduction/"
foot_a_2_label: "Scripts"
foot_a_2_url: "/scripts/overview/"
foot_a_3_label: "Workstation"
foot_a_3_url: "/workstation/overview/"
foot_a_4_label: "Changelog"
foot_a_4_url: "/changelog/"
foot_b_title: "Resources"
foot_b_1_label: "CachyOS Wiki"
foot_b_1_url: "https://wiki.cachyos.org"
foot_b_2_label: "T2 Linux Project"
foot_b_2_url: "https://t2linux.org"
foot_b_3_label: "arch-mact2 Mirror"
foot_b_3_url: "https://mirror.funami.tech/arch-mact2/"
foot_b_4_label: "GitHub"
foot_b_4_url: "https://github.com/sebastienrousseau/iceunit"
foot_c_title: "Site"
foot_c_1_label: "Accessibility"
foot_c_1_url: "/accessibility/"
foot_c_2_label: "Privacy"
foot_c_2_url: "/privacy/"
foot_c_3_label: "RSS"
foot_c_3_url: "/rss.xml"
foot_c_4_label: "Sitemap"
foot_c_4_url: "/sitemap.xml"
side_label: "Workstation pages"
side_1_h: "Workstation"
side_1_1_label: "Overview"
side_1_1_url: "/workstation/overview/"
side_1_2_label: "05 · Desktop Base"
side_1_2_url: "/workstation/05-desktop-base/"
side_1_3_label: "00 · AI Dev Stack"
side_1_3_url: "/workstation/00-ai-dev-workstation/"
side_1_4_label: "10 · Niri & Dux Shell"
side_1_4_url: "/workstation/10-niri-setup/"
side_1_5_label: "20 · DevOps Tools"
side_1_5_url: "/workstation/20-devops-tools/"
side_1_6_label: "30 · Security Tools"
side_1_6_url: "/workstation/30-security-tools/"
side_1_7_label: "40 · Dotfiles Link"
side_1_7_url: "/workstation/40-dotfiles-link/"
side_1_8_label: "50 · Mise Plugins"
side_1_8_url: "/workstation/50-mise-plugins/"
nav_1_cur: ""
nav_2_cur: ""
nav_3_cur: " aria-current=\"true\""
nav_4_cur: ""
nav_5_cur: ""
side_1_1_cur: ""
side_1_2_cur: ""
side_1_3_cur: ""
side_1_4_cur: ""
side_1_5_cur: ""
side_1_6_cur: ""
side_1_7_cur: ""
side_1_8_cur: " aria-current=\"page\""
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
