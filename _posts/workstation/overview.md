---
title: "Workstation Overview | CachyOS on MacBook Air 2020"
description: "Overview of the workstation provisioning modules for CachyOS on the MacBook Air 2020: Niri, Dux Shell, AI dev, DevOps, security, and mise."
keywords: "Workstation Overview, Niri, Dux Shell, CachyOS, MacBook Air 2020, T2"
date: "2026-12-29"
layout: "doc"
language: "en-GB"
locale: "en_GB"
url: "https://iceunit.com/workstation/overview/"
permalink: "https://iceunit.com/workstation/overview/"
schema: "page"
schema_type: "WebPage"
changefreq: "monthly"
headline: "Workstation Overview"
item_pub_date: "Tue, 29 Dec 2026 08:00:00 +0000"
last_build_date: "Tue, 29 Dec 2026 08:00:00 +0000"
robots: "index, follow"
eyebrow: "Workstation"
section: "Workstation"
section_href: "/workstation/overview/"
prev_href: "/scripts/99-verify-install/"
prev_label: "99 · Verify Install"
next_href: "/workstation/05-desktop-base/"
next_label: "05 · Desktop Base"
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
side_1_1_cur: " aria-current=\"page\""
side_1_2_cur: ""
side_1_3_cur: ""
side_1_4_cur: ""
side_1_5_cur: ""
side_1_6_cur: ""
side_1_7_cur: ""
side_1_8_cur: ""
---
In addition to the core T2 hardware modules in `scripts/`, `iceunit` includes modular workstation provisioning scripts in `workstation/` that deliver a Retina-scaled **Niri + Dux Shell (`dux-shell`)** Wayland desktop and optional engineering toolchains.

## Available Modules

| Script | Purpose | Profile | Run As | Docs |
|---|---|---|---|---|
| [`05-desktop-base.sh`](/workstation/05-desktop-base/) | Niri, Dux Shell, `greetd-tuigreet`, Portals & Fonts | **Core (`--minimal`)** | `sudo` (`make desktop`) | [Reference](/workstation/05-desktop-base/) |
| [`10-niri-setup.sh`](/workstation/10-niri-setup/) | Retina `1.6x` KDL, Trackpad, Ghostty & DMS Service | **Core (`--minimal`)** | User (`make niri`) | [Reference](/workstation/10-niri-setup/) |
| [`00-ai-dev-workstation.sh`](/workstation/00-ai-dev-workstation/) | AI/LLM, Containers & Developer Stack | Full (Optional) | `sudo` (`make ai-dev`) | [Reference](/workstation/00-ai-dev-workstation/) |
| [`20-devops-tools.sh`](/workstation/20-devops-tools/) | Kubernetes & Terraform Cloud-Native Stack | Full (Optional) | `sudo` (`make devops`) | [Reference](/workstation/20-devops-tools/) |
| [`30-security-tools.sh`](/workstation/30-security-tools/) | UFW Firewall, Gitleaks & SOPS Hardening | Full (Optional) | `sudo` (`make security`) | [Reference](/workstation/30-security-tools/) |
| [`40-dotfiles-link.sh`](/workstation/40-dotfiles-link/) | User-Aware Symbolic Configuration Links | Full (Optional) | User (`make dotfiles`) | [Reference](/workstation/40-dotfiles-link/) |
| [`50-mise-plugins.sh`](/workstation/50-mise-plugins/) | Mise Plugin Infrastructure for AI CLIs | Full (Optional) | User (`make mise-plugins`) | [Reference](/workstation/50-mise-plugins/) |

## Unified Profiles (`full` vs `--minimal`)

`bash install.sh` executes every module in thermal-safe order:

- **`bash install.sh`** (full profile): runs all 7 core hardware + Niri + Dux Shell tasks followed by the application suite, AI/DevOps/Security modules, dotfiles links, and `mise` plugins.
- **`bash install.sh --minimal`** (minimal laptop desktop): runs only the 5 core T2 hardware modules plus `05-desktop-base.sh` and `10-niri-setup.sh`.

Every module can also be run individually via `make` (with `DRY_RUN=1` to preview actions without modifying the system).

## Design Principles

- **SUDO_USER Aware**: User-facing scripts resolve the real desktop user via `getent passwd "$SUDO_USER"`, never writing user configs into `/root`.
- **Single-Transaction Batching**: Desktop packages are installed in one `pacman -S --needed` transaction to avoid repeated `alpm` hook passes.
- **Idempotent & Backed Up**: Pre-existing user configs are backed up to `.bak` before Iceunit writes managed files.
