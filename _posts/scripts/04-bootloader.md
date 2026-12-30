---
title: "04-bootloader.sh | CachyOS on MacBook Air 2020"
description: "04-bootloader.sh provides Limine management, EFI boot order, optional rEFInd, and BTRFS snapshot boot guidance."
keywords: "04-bootloader.sh, CachyOS, MacBook Air 2020, T2"
date: "2026-12-08"
layout: "doc"
language: "en-GB"
locale: "en_GB"
url: "https://iceunit.com/scripts/04-bootloader/"
permalink: "https://iceunit.com/scripts/04-bootloader/"
schema: "page"
schema_type: "SoftwareSourceCode"
changefreq: "monthly"
headline: "04-bootloader.sh"
item_pub_date: "Tue, 08 Dec 2026 08:00:00 +0000"
last_build_date: "Tue, 08 Dec 2026 08:00:00 +0000"
robots: "index, follow"
eyebrow: "Core Scripts"
section: "Scripts"
section_href: "/scripts/overview/"
prev_href: "/scripts/03-optimise/"
prev_label: "03 · Optimise"
next_href: "/scripts/05-mount-vault/"
next_label: "05 · Mount Vault"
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
side_1_2_cur: ""
side_1_3_cur: ""
side_1_4_cur: ""
side_1_5_cur: ""
side_1_6_cur: ""
side_1_7_cur: " aria-current=\"page\""
side_1_8_cur: ""
side_1_9_cur: ""
side_1_10_cur: ""
side_1_11_cur: ""
side_1_12_cur: ""
---
**Status: Recommended**

Interactive bootloader management for the MacBook Air 2020 running CachyOS with Limine.
 Provides boot status display, kernel cmdline updates, optional rEFInd installation, EFI boot order management, and a BTRFS snapshot boot guide.

## Usage

```bash
# Interactive menu
sudo bash scripts/04-bootloader.sh

# Direct subcommands
bash scripts/04-bootloader.sh status
sudo bash scripts/04-bootloader.sh cmdline
sudo bash scripts/04-bootloader.sh refind
sudo bash scripts/04-bootloader.sh bootorder
bash scripts/04-bootloader.sh snapshots

# Preview without changes
sudo bash scripts/04-bootloader.sh --dry-run
bash scripts/04-bootloader.sh --help
```

| Flag | Description |
|---|---|
| `--dry-run` | Preview all actions without modifying the system |
| `--help` | Show usage information and exit |

## Subcommands

| Command | Root | Description |
|---|---|---|
| `status` | No | Show current boot config: Limine version, EFI entries, kernel, snapshots, cmdline |
| `cmdline` | Yes | Update `/etc/kernel/cmdline` with recommended MacBook Air 2020 parameters |
| `refind` | Yes | Install rEFInd as a secondary graphical boot picker alongside Limine |
| `bootorder` | Yes | Manage EFI boot order between CachyOS, macOS, and other OSes |
| `snapshots` | No | Display BTRFS snapshot boot guide and list current snapshots |

## Limine vs rEFInd

| Feature | Limine (current) | rEFInd |
|---|---|---|
| BTRFS snapshot booting | Native via `limine-snapper-sync` | Not supported |
| Kernel auto-detection | Via `limine-entry-tool` | Auto-scans ESP |
| Graphical boot menu | Text-based | Graphical with mouse |
| macOS dual-boot | Via EFI variables | Auto-detects macOS |
| CachyOS integration | Native | Manual config |

The script recommends keeping Limine as primary and installing rEFInd as a secondary option accessible via the Option key at startup.

## Boot Order Management

EFI boot entry IDs are detected dynamically from `efibootmgr` output — no hardcoded IDs. Options include:

- Boot into macOS once (next boot only, then reverts)
- Boot into CachyOS next
- Set a permanent boot order
- Show all EFI entries with details

## BTRFS Snapshot Booting

To boot from a snapshot:

1. Hold **Space** at the Limine splash screen
2. Select **CachyOS** then **Snapshots**
3. Choose a snapshot by date and description

To roll back permanently: `sudo snapper rollback <number>` then reboot.

## Files Modified

| Path | Purpose |
|---|---|
| `/etc/kernel/cmdline` | Kernel parameters (cmdline subcommand) |
| `/boot/limine.conf` | Regenerated by `limine-entry-tool` (not edited directly) |
| `/boot/EFI/refind/refind.conf` | rEFInd config (refind subcommand) |

## Prerequisites

- `efibootmgr` (for boot order management)
- `limine-entry-tool` (for cmdline regeneration)
- `snapper` (for snapshot listing)

<div class="callout callout-tip" role="note">

**Source**

View the full source on [GitHub](https://github.com/sebastienrousseau/iceunit/blob/main/scripts/04-bootloader.sh).

</div>

<p class="verified-on"><span class="verified-icon" aria-hidden="true">✓</span> Verified on <time datetime="2026-04-01">1 April 2026</time> · MacBook Air 2020 · CachyOS 6.19.x-cachyos</p>
