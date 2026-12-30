---
title: "Scripts Overview | CachyOS on MacBook Air 2020"
description: "Overview of CachyOS MacBook Air 2020 automation scripts with run order, design principles, and shell compatibility."
keywords: "Scripts Overview, CachyOS, MacBook Air 2020, T2"
date: "2026-12-08"
layout: "doc"
language: "en-GB"
locale: "en_GB"
url: "https://iceunit.com/scripts/overview/"
permalink: "https://iceunit.com/scripts/overview/"
schema: "page"
schema_type: "SoftwareSourceCode"
changefreq: "monthly"
headline: "Scripts Overview"
item_pub_date: "Tue, 08 Dec 2026 08:00:00 +0000"
last_build_date: "Tue, 08 Dec 2026 08:00:00 +0000"
robots: "index, follow"
eyebrow: "Core Scripts"
section: "Scripts"
section_href: "/scripts/overview/"
prev_href: "/guide/faq/"
prev_label: "FAQ"
next_href: "/scripts/00-system-init/"
next_label: "00 · System Init"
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
side_1_1_cur: " aria-current=\"page\""
side_1_2_cur: ""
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
All scripts live in the `scripts/` directory. They are numbered to indicate the recommended run order.

## Run Order

| Script | Purpose | Status | Run As |
|---|---|---|---|
| [`00-setup-vault.sh`](/scripts/00-setup-vault/) | First-time LUKS2 encrypted vault creation | Optional | `make vault` |
| [`00-system-init.sh`](/scripts/00-system-init/) | **Smart** — synchronise all required packages | **Mandatory** | `sudo make init` |
| [`01-thermal-setup.sh`](/scripts/01-thermal-setup/) | **Critical** — fix fan/thermal control | **Mandatory** | `make thermal` |
| [`02-wifi-firmware.sh`](/scripts/02-wifi-firmware/) | Wi-Fi & Bluetooth firmware management | **Mandatory** | `make wifi` |
| [`03-optimise.sh`](/scripts/03-optimise/) | System-wide post-install optimisation | Recommended | `make optimise` |
| [`04-bootloader.sh`](/scripts/04-bootloader/) | Limine management & rEFInd dual-boot | Recommended | `make bootloader` |
| [`05-mount-vault.sh`](/scripts/05-mount-vault/) | Unlock and mount the code vault | Optional | `make mount` |
| [`06-unmount-vault.sh`](/scripts/06-unmount-vault/) | Lock and unmount the code vault | Optional | `make unmount` |
| [`07-install-apps.sh`](/scripts/07-install-apps/) | Standard application suite | Recommended | `make apps` |
| [`08-maintenance.sh`](/scripts/08-maintenance/) | Periodic system maintenance | Recommended | `make maintenance` |
| [`99-verify-install.sh`](/scripts/99-verify-install/) | **Audit** — verify system health | Recommended | `make verify` |

All scripts support dry-run mode: `make <target> DRY_RUN=1` (e.g. `make thermal DRY_RUN=1`).

## Design Principles

All scripts follow these conventions:

- **`#!/usr/bin/env bash`** — always run under bash, never rely on the calling shell
- **`set -Eeuo pipefail`** — exit on error, inherited ERR traps, undefined variables, or pipe failures
- **`--dry-run` flag** — every script supports `--dry-run` to preview changes without modifying the system
- **`--help` flag** — every script displays usage information with `--help`
- **`find` instead of globs** — glob patterns (`applesmc.*`) fail in fish shell when called via `sudo bash`; all path discovery uses `find`
- **Idempotent** — safe to run multiple times; existing configs are backed up, not overwritten blindly
- **Colour output** — consistent `[OK]`, `[INFO]`, `[WARN]`, `[ERROR]` prefixes

## Shell Compatibility Note

Use `make` targets to run scripts (e.g. `make thermal`). The Makefile handles `sudo` and `bash` automatically. If running scripts directly, use `sudo bash scripts/01-thermal-setup.sh` — always specify `bash` explicitly. If you use fish shell and run `sudo scripts/01-thermal-setup.sh` without the `bash`, fish will try to execute it directly and glob patterns may still cause issues even with the shebang present.

## Testing & Verification

The project includes an interactive Go-based installer (`make install`) and a comprehensive audit tool (`make verify`).

```bash
make verify             # Run the Iceunit system health audit
make test-all           # Run all tests (Lint, BATS, Go, Docker)
```

CI runs all checks automatically on every push and pull request.
