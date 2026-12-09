---
title: "03-optimise.sh | CachyOS on MacBook Air 2020"
description: "03-optimise.sh applies kernel params, sysctl tuning, TLP power management, PipeWire audio, and suspend service."
keywords: "03-optimise.sh, CachyOS, MacBook Air 2020, T2"
date: "2026-12-08"
layout: "doc"
language: "en-GB"
locale: "en_GB"
url: "https://iceunit.com/scripts/03-optimise/"
permalink: "https://iceunit.com/scripts/03-optimise/"
schema: "page"
schema_type: "SoftwareSourceCode"
changefreq: "monthly"
headline: "03-optimise.sh"
item_pub_date: "Tue, 08 Dec 2026 08:00:00 +0000"
last_build_date: "Tue, 08 Dec 2026 08:00:00 +0000"
robots: "index, follow"
eyebrow: "Core Scripts"
section: "Scripts"
section_href: "/scripts/overview/"
prev_href: "/scripts/02-wifi-firmware/"
prev_label: "02 · Wi-Fi Firmware"
next_href: "/scripts/04-bootloader/"
next_label: "04 · Bootloader"
name: "CachyOS on MacBook Air 2020"
short_name: "iceunit"
author: "Sebastien Rousseau"
hreflang: "en"
brand_label: "CachyOS · MacBook Air 2020"
site_description: "Complete guide to installing and optimising CachyOS on the 2020 Intel MacBook Air (MacBookAir9,1) with T2 chip support."
logo: "https://cloudcdn.pro/iceunit/v1/logos/iceunit.svg"
favicon: "https://cloudcdn.pro/iceunit/v1/favicons/favicon.svg"
icon_apple: "https://cloudcdn.pro/iceunit/v1/logos/iceunit.png"
img_origin: "https://cloudcdn.pro"
og_image: "https://cloudcdn.pro/iceunit/v1/images/og-image.png"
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
side_1_6_cur: " aria-current=\"page\""
side_1_7_cur: ""
side_1_8_cur: ""
side_1_9_cur: ""
side_1_10_cur: ""
side_1_11_cur: ""
side_1_12_cur: ""
---
**Status: Recommended**

Applies post-install system optimisations for the MacBook Air 2020 running CachyOS.
 Covers kernel parameters, sysctl tuning, TLP power management, PipeWire audio, BTRFS options, suspend/resume, and package installation.

## Usage

```bash
# Full system optimisation (requires root)
sudo bash scripts/03-optimise.sh

# Audio fix only (no root required)
bash scripts/03-optimise.sh --audio-only
systemctl --user restart pipewire pipewire-pulse

# Preview without changes
sudo bash scripts/03-optimise.sh --dry-run
bash scripts/03-optimise.sh --help
```

| Flag | Description |
|---|---|
| `--dry-run` | Preview all actions without modifying the system |
| `--audio-only` | Apply PipeWire audio config only (no root required) |
| `--help` | Show usage information and exit |

## Execution Model

| Invocation | Sections |
|---|---|
| `sudo bash 03-optimise.sh` | Kernel params, sysctl, TLP, BTRFS, sleep, packages, ZRAM check, power profiles; then calls `--audio-only` as `$SUDO_USER` |
| `bash 03-optimise.sh --audio-only` | PipeWire audio config only (user-level) |
| `bash 03-optimise.sh` (no sudo) | Audio fix, ZRAM check, power profiles check |

## What It Does

### 1. Kernel Parameters
Appends to `/etc/kernel/cmdline`: `intel_idle.max_cstate=4`, `snd_hda_intel.power_save=0`, `mem_sleep_default=deep`. Skips any parameter already present.

### 2. sysctl Rules
Writes `/etc/sysctl.d/99-macbook-air-2020.conf` with `vm.swappiness=133` (optimised for ZRAM), `vm.vfs_cache_pressure=50`, NVMe-friendly writeback intervals (`1500` centisecs), TCP Fast Open, and NMI watchdog disabled.

### 3. TLP Drop-in Config
Writes `/etc/tlp.d/10-macbook-air-2020.conf` with Ice Lake CPU tuning, Wi-Fi power management disabled, USB autosuspend disabled, and T2 audio power save disabled.

### 4. BTRFS Mount Options
Displays recommended fstab options (`noatime,compress=zstd:1,space_cache=v2,discard=async`). Applies `noatime` live via remount. The root UUID is detected automatically.

### 5. PipeWire Audio
Writes `~/.config/pipewire/pipewire.conf.d/10-t2-macbook-audio.conf` with `quantum=1024`, `min-quantum=256`, `max-quantum=2048` at 48 kHz.

### 6. Suspend / Resume
Confirms deep sleep is active. Installs `macbook-suspend-fix.service` that reloads `apple-bce` on resume.

### 7. ZRAM Verification
Confirms ZRAM is configured (no changes made).

### 8. Intel i915 GUC/HUC
Writes `/etc/modprobe.d/i915.conf` with `enable_guc=3 enable_fbc=1` to offload GPU scheduling and video decode to firmware. Reduces CPU load during video playback on the Ice Lake Iris Plus G7.

### 9. RTC UTC Clock Sync
Sets the hardware clock to UTC (`timedatectl set-local-rtc 0`) to match macOS, which also uses UTC. Prevents the clock from jumping by several hours each time you switch operating systems.

### 10. Power Profiles Check
Warns if both TLP and `power-profiles-daemon` are active. Does **not** disable either — this is a manual decision.

## Files Modified

| Path | Purpose |
|---|---|
| `/etc/kernel/cmdline` | Kernel boot parameters |
| `/etc/sysctl.d/99-macbook-air-2020.conf` | sysctl tuning rules |
| `/etc/tlp.d/10-macbook-air-2020.conf` | TLP power management drop-in |
| `~/.config/pipewire/pipewire.conf.d/10-t2-macbook-audio.conf` | PipeWire audio buffer config |
| `/etc/systemd/system/macbook-suspend-fix.service` | Suspend resume fix |
| `/etc/modprobe.d/i915.conf` | Intel GUC/HUC firmware offloading |

## Prerequisites

- Root access for all sections except `--audio-only`
- TLP installed (`pacman -S tlp`) for power management section
- PipeWire running for audio section

<div class="callout callout-tip" role="note">

**Source**

View the full source on [GitHub](https://github.com/sebastienrousseau/iceunit/blob/main/scripts/03-optimise.sh).

</div>

<p class="verified-on"><span class="verified-icon" aria-hidden="true">✓</span> Verified on <time datetime="2026-04-01">1 April 2026</time> · MacBook Air 2020 · CachyOS 6.19.x-cachyos</p>
