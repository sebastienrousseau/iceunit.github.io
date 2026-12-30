---
title: "Dotfiles Link | CachyOS on MacBook Air 2020"
description: "40-dotfiles-link.sh manages symbolic links from your local ~/.dotfiles repository to the system configuration directories on CachyOS."
keywords: "Dotfiles Link, CachyOS, MacBook Air 2020, T2"
date: "2026-12-08"
layout: "doc"
language: "en-GB"
locale: "en_GB"
url: "https://iceunit.com/workstation/40-dotfiles-link/"
permalink: "https://iceunit.com/workstation/40-dotfiles-link/"
schema: "page"
schema_type: "WebPage"
changefreq: "monthly"
headline: "Dotfiles Link"
item_pub_date: "Tue, 08 Dec 2026 08:00:00 +0000"
last_build_date: "Tue, 08 Dec 2026 08:00:00 +0000"
robots: "index, follow"
eyebrow: "Workstation"
section: "Workstation"
section_href: "/workstation/overview/"
prev_href: "/workstation/30-security-tools/"
prev_label: "30 · Security Tools"
next_href: "/workstation/50-mise-plugins/"
next_label: "50 · Mise Plugins"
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
side_1_7_cur: " aria-current=\"page\""
side_1_8_cur: ""
---
**Status: Optional**

The `40-dotfiles-link.sh` script automates the creation of symbolic links from your local dotfiles repository to the system configuration directories.

## How It Works

1. Checks that `~/.dotfiles` exists. If missing, the script exits with a warning.
2. Creates `~/.config` if it does not already exist.
3. Calls `link_file()` for each mapping listed below. `link_file` accepts a source path and a destination path.

## Current Mappings

| Source | Destination | Type |
|--------|-------------|------|
| `~/.dotfiles/config/nvim` | `~/.config/nvim` | Directory |
| `~/.dotfiles/config/starship.toml` | `~/.config/starship.toml` | File |
| `~/.dotfiles/config/ghostty` | `~/.config/ghostty` | Directory |
| `~/.dotfiles/config/niri` | `~/.config/niri` | Directory |

## Safety

The `link_file` helper never overwrites existing files or directories. Before creating a symlink it checks whether the destination already exists — if it does, the link is skipped and a timestamped log message records the decision. This means you can re-run the script at any time without risking data loss.

## Running

```bash
bash workstation/40-dotfiles-link.sh
```

## Adding Your Own

To link additional dotfiles, add a `link_file` call to the script:

```bash
link_file "$HOME/.dotfiles/config/tmux/tmux.conf" "$HOME/.config/tmux/tmux.conf"
```

The function handles directory creation, existence checks, and logging automatically.

<div class="callout callout-tip" role="note">

**Source**

View the full source on [GitHub](https://github.com/sebastienrousseau/iceunit/blob/main/workstation/40-dotfiles-link.sh).

</div>

<p class="verified-on"><span class="verified-icon" aria-hidden="true">✓</span> Verified on <time datetime="2026-04-01">1 April 2026</time> · MacBook Air 2020 · CachyOS 6.19.x-cachyos</p>
