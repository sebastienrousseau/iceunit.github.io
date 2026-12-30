---
title: "System Initialization | CachyOS on MacBook Air 2020"
description: "Intelligent package synchronisation for Iceunit. Scans the local system and only installs missing dependencies for all project modules."
keywords: "System Initialization, CachyOS, MacBook Air 2020, T2"
date: "2026-12-08"
layout: "doc"
language: "en-GB"
locale: "en_GB"
url: "https://iceunit.com/scripts/00-system-init/"
permalink: "https://iceunit.com/scripts/00-system-init/"
schema: "page"
schema_type: "SoftwareSourceCode"
changefreq: "monthly"
headline: "System Initialization"
item_pub_date: "Tue, 08 Dec 2026 08:00:00 +0000"
last_build_date: "Tue, 08 Dec 2026 08:00:00 +0000"
robots: "index, follow"
eyebrow: "Core Scripts"
section: "Scripts"
section_href: "/scripts/overview/"
prev_href: "/scripts/overview/"
prev_label: "Overview"
next_href: "/scripts/00-setup-vault/"
next_label: "00 · Setup Vault"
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
side_label: "Scripts pages"
side_1_h: "Core Scripts"
side_1_1_label: "Overview"
side_1_1_url: "/scripts/overview/"
side_1_2_label: "00 · System Init"
side_1_2_url: "/scripts/00-system-init/"
side_1_3_label: "00 · Setup Vault"
side_1_3_url: "/scripts/00-setup-vault/"
side_1_4_label: "01 · Thermal Setup"
side_1_4_url: "/scripts/01-thermal-setup/"
side_1_5_label: "02 · Wi-Fi Firmware"
side_1_5_url: "/scripts/02-wifi-firmware/"
side_1_6_label: "03 · Optimise"
side_1_6_url: "/scripts/03-optimise/"
side_1_7_label: "04 · Bootloader"
side_1_7_url: "/scripts/04-bootloader/"
side_1_8_label: "05 · Mount Vault"
side_1_8_url: "/scripts/05-mount-vault/"
side_1_9_label: "06 · Unmount Vault"
side_1_9_url: "/scripts/06-unmount-vault/"
side_1_10_label: "07 · Install Apps"
side_1_10_url: "/scripts/07-install-apps/"
side_1_11_label: "08 · Maintenance"
side_1_11_url: "/scripts/08-maintenance/"
side_1_12_label: "99 · Verify Install"
side_1_12_url: "/scripts/99-verify-install/"
nav_1_cur: ""
nav_2_cur: " aria-current=\"true\""
nav_3_cur: ""
nav_4_cur: ""
nav_5_cur: ""
side_1_1_cur: ""
side_1_2_cur: " aria-current=\"page\""
side_1_3_cur: ""
side_1_4_cur: ""
side_1_5_cur: ""
side_1_6_cur: ""
side_1_7_cur: ""
side_1_8_cur: ""
side_1_9_cur: ""
side_1_10_cur: ""
side_1_11_cur: ""
side_1_12_cur: ""
---
**Status: Mandatory**

The `00-system-init.sh` script is the entry point for the Iceunit configuration.
 It ensures that all 50+ packages required by the hardware, dev, and security modules are present.

## How it Works

1. **Pre-flight Audit**: It batch-queries `pacman -Qq` with all package names in a single fork, then builds an associative-array lookup to identify missing packages in O(1) per package.
2. **Intelligent Skip**: If all required packages are already installed, it skips the network synchronisation entirely.
3. **Mirror Ranking**: Skips ranking if the mirrorlist was refreshed within the last 24 hours. Otherwise, ranks mirrors using `cachyos-rate-mirrors`, `rate-mirrors`, or `reflector` (whichever is available) for faster downloads.
4. **Conflict Resolution**: It automatically handles known file conflicts (e.g., untracked `ollama` directories) to ensure a smooth transaction.
5. **Optimised Sync**: It bundles all missing packages into a single `pacman` transaction to minimise database locks and disk I/O.

## Usage

```bash
bash scripts/00-system-init.sh [--dry-run] [--yes] [--help]
```

| Flag | Description |
|---|---|
| `--dry-run` | Preview actions without modifying the system |
| `--yes` | Skip confirmation prompts |
| `--help` | Display usage information |

## Running

```bash
# Usually run as part of the main installer
sudo make install

# Or run individually
sudo make init
```

## Package List

The script manages a comprehensive stack including:
- **Core Hardware**: `mbpfan`, `tlp`, `pipewire`, `limine`, `snapper`, `cryptsetup`.
- **AI Dev Stack**: `neovim`, `docker`, `podman`, `python`, `nodejs`, `rust`, `go`, `ollama`.
- **Tooling**: `kubectl`, `terraform`, `ansible`, `gitleaks`, `sops`, `ufw`.

<p class="verified-on"><span class="verified-icon" aria-hidden="true">✓</span> Verified on <time datetime="2026-04-01">1 April 2026</time> · MacBook Air 2020 · CachyOS 6.19.x-cachyos</p>
