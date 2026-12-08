---
title: "02-wifi-firmware.sh | CachyOS on MacBook Air 2020"
description: "02-wifi-firmware.sh manages Broadcom BCM4377b Wi-Fi and Bluetooth firmware with verify, backup, restore, and install."
keywords: "02-wifi-firmware.sh, CachyOS, MacBook Air 2020, T2"
author: "Sebastien Rousseau"
date: "2026-12-08"
layout: "scripts"
language: "en-GB"
hreflang: "en"
locale: "en_GB"
url: "https://iceunit.com/scripts/02-wifi-firmware/"
permalink: "https://iceunit.com/scripts/02-wifi-firmware/"
name: "CachyOS on MacBook Air 2020"
short_name: "iceunit"
schema: "page"
schema_type: "SoftwareSourceCode"
changefreq: "monthly"
headline: "02-wifi-firmware.sh"
item_pub_date: "Tue, 08 Dec 2026 08:00:00 +0000"
last_build_date: "Tue, 08 Dec 2026 08:00:00 +0000"
robots: "index, follow"
eyebrow: "Core Scripts"
section: "Scripts"
section_href: "/scripts/overview/"
prev_href: "/scripts/01-thermal-setup/"
prev_label: "01 · Thermal Setup"
next_href: "/scripts/03-optimise/"
next_label: "03 · Optimise"
---
**Status: Mandatory**

Manages Broadcom BCM4377b Wi-Fi and BRCM4377 Bluetooth firmware for the MacBook Air 2020.
 Provides verification, backup, restore, and re-installation capabilities.

## Usage

```bash
# Interactive menu
bash scripts/02-wifi-firmware.sh

# Direct subcommands
bash scripts/02-wifi-firmware.sh verify
bash scripts/02-wifi-firmware.sh backup
sudo bash scripts/02-wifi-firmware.sh restore
sudo bash scripts/02-wifi-firmware.sh install-pkg
bash scripts/02-wifi-firmware.sh guide

# Preview without changes
bash scripts/02-wifi-firmware.sh --dry-run
bash scripts/02-wifi-firmware.sh --help
```

| Flag | Description |
|---|---|
| `--dry-run` | Preview all actions without modifying the system |
| `--help` | Show usage information and exit |

## Subcommands

| Command | Root | Description |
|---|---|---|
| `verify` | No | Check that all required firmware files are present and test Wi-Fi/BT interfaces |
| `backup` | No | Copy firmware files to `~/.config/firmware-backup/brcm/` with a manifest |
| `restore` | Yes | Restore firmware from the backup directory and reload `brcmfmac` |
| `install-pkg` | Yes | Download and install the `apple-bcm-firmware` package from the arch-mact2 mirror |
| `guide` | No | Display the macOS firmware extraction guide for fresh installs |

## Firmware Files

The MacBook Air 2020 (board ID: `fiji`) requires:

| File | Purpose |
|---|---|
| `brcmfmac4377b3-pcie.apple,fiji.bin` | Wi-Fi firmware binary |
| `brcmfmac4377b3-pcie.apple,fiji.clm_blob` | Wi-Fi regulatory data |
| `brcmfmac4377b3-pcie.apple,fiji.txcap_blob` | Wi-Fi TX power caps |
| `brcmbt4377b3-apple,formosa.bin` | Bluetooth firmware |
| `brcmbt4377b3-apple,formosa.ptb` | Bluetooth patch RAM |

All files live in `/lib/firmware/brcm/`.

## Backup Location

Backups are stored at `~/.config/firmware-backup/brcm/` with a `MANIFEST.txt` listing file sizes and backup date.

## Files Modified

| Path | Purpose |
|---|---|
| `/lib/firmware/brcm/brcmfmac4377*` | Wi-Fi firmware (restore/install-pkg) |
| `/lib/firmware/brcm/brcmbt4377*` | Bluetooth firmware (restore/install-pkg) |
| `~/.config/firmware-backup/brcm/` | Backup directory (backup) |

## Prerequisites

- `curl` (for `install-pkg`)
- Internet connectivity (for `install-pkg`)
- Backup must exist before running `restore`

<div class="callout callout-tip" role="note">

**Source**

View the full source on [GitHub](https://github.com/sebastienrousseau/iceunit/blob/main/scripts/02-wifi-firmware.sh).

</div>

<p class="verified-on"><span class="verified-icon" aria-hidden="true">✓</span> Verified on <time datetime="2026-04-01">1 April 2026</time> · MacBook Air 2020 · CachyOS 6.19.x-cachyos</p>
