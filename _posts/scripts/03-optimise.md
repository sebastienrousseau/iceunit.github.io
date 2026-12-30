---
title: "03-optimise.sh | CachyOS on MacBook Air 2020"
description: "03-optimise.sh tunes Ice Lake kernel params, sysctl, TLP + tlp-pd D-Bus profiles, BTRFS fstab, PipeWire audio, and dual T2 suspend hooks."
keywords: "03-optimise.sh, TLP, tlp-pd, PipeWire, BTRFS, CachyOS, MacBook Air 2020, T2"
date: "2026-12-29"
layout: "doc"
language: "en-GB"
locale: "en_GB"
url: "https://iceunit.com/scripts/03-optimise/"
permalink: "https://iceunit.com/scripts/03-optimise/"
schema: "page"
schema_type: "SoftwareSourceCode"
changefreq: "monthly"
headline: "03-optimise.sh"
item_pub_date: "Tue, 29 Dec 2026 08:00:00 +0000"
last_build_date: "Tue, 29 Dec 2026 08:00:00 +0000"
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
side_1_6_cur: " aria-current=\"page\""
side_1_7_cur: ""
side_1_8_cur: ""
side_1_9_cur: ""
side_1_10_cur: ""
side_1_11_cur: ""
side_1_12_cur: ""
---
**Status: Recommended (Core Profile)**

Applies post-install hardware and kernel optimisations for the MacBook Air 2020 (`MacBookAir9,1`) running CachyOS: kernel parameters, `sysctl` rules, TLP + `tlp-pd` power profiles, automatic BTRFS `/etc/fstab` tuning, PipeWire audio buffers, dual-driver T2 resume hook, and `hid_apple` media-key defaults.

## Usage

```bash
# Full system optimisation (with unattended BTRFS fstab & tlp-pd configuration)
sudo bash scripts/03-optimise.sh --yes

# Audio buffer config only (no root required)
bash scripts/03-optimise.sh --audio-only
systemctl --user restart pipewire pipewire-pulse

# Preview without changes
sudo bash scripts/03-optimise.sh --dry-run
```

| Flag | Description |
|---|---|
| `--dry-run` | Preview all actions without modifying the system |
| `--yes` | Non-interactive mode: auto-tunes `/etc/fstab` (with `.bak`) and masks conflicting `power-profiles-daemon` |
| `--audio-only` | Apply user-level PipeWire audio buffer configuration only |
| `--help` | Show usage information and exit |

## What It Does

1. **Kernel Parameters (`/etc/kernel/cmdline`)**: appends `intel_idle.max_cstate=4`, `snd_hda_intel.power_save=0`, `mem_sleep_default=deep`, `intel_iommu=on`, and `iommu=pt`, then runs `limine-entry-tool` when present.
2. **ZRAM & NVMe `sysctl` (`/etc/sysctl.d/99-macbook-air-2020.conf`)**: sets `vm.swappiness=133`, `vm.vfs_cache_pressure=50`, `1500` cs writeback intervals, TCP Fast Open (`3`), and `kernel.nmi_watchdog=0`.
3. **TLP Drop-in (`/etc/tlp.d/10-macbook-air-2020.conf`)**: disables USB autosuspend (`USB_AUTOSUSPEND=0`) for T2 VHCI stability, disables Wi-Fi power management, and enables battery PCIe ASPM (`powersupersave`).
4. **BTRFS Mount Options (`/etc/fstab`)**: applies `noatime` live and, in `--yes` mode, backs up `/etc/fstab.bak` and adds `noatime,compress=zstd:1,space_cache=v2,discard=async`.
5. **PipeWire T2 Audio (`10-t2-macbook-audio.conf`)**: configures `48000 Hz`, `quantum=1024`, `min-quantum=256`, `max-quantum=2048` for the real desktop user.
6. **Suspend Fix & `hid_apple`**: installs `macbook-suspend-fix.service` reloading `t2bce_vhci`/`t2bce_audio` or `apple-bce` on resume, and writes `/etc/modprobe.d/hid_apple.conf` (`fnmode=1`).
7. **Intel `i915` GuC/HuC & UTC Clock**: writes `/etc/modprobe.d/i915.conf` (`enable_guc=3 enable_fbc=1`) and sets `timedatectl set-local-rtc 0`.
8. **D-Bus Power Profiles (`tlp-pd`)**: enables `tlp-pd.service` alongside `tlp.service` for Dux Shell Control Center integration.

## Files Modified

| Path | Purpose |
|---|---|
| `/etc/kernel/cmdline` | Kernel boot parameters |
| `/etc/fstab` (and `/etc/fstab.bak`) | BTRFS `noatime,compress=zstd:1,space_cache=v2,discard=async` |
| `/etc/sysctl.d/99-macbook-air-2020.conf` | ZRAM and NVMe `sysctl` rules |
| `/etc/tlp.d/10-macbook-air-2020.conf` | TLP power management drop-in |
| `~/.config/pipewire/pipewire.conf.d/10-t2-macbook-audio.conf` | PipeWire audio buffer configuration |
| `/etc/systemd/system/macbook-suspend-fix.service` | Dual `apple-bce` / `t2bce` resume service |
| `/etc/modprobe.d/hid_apple.conf` | Apple top-row media/brightness default (`fnmode=1`) |
| `/etc/modprobe.d/i915.conf` | Intel Iris Plus G7 GuC/HuC firmware offload |

<div class="callout callout-tip" role="note">

**Source**

View the full source on [GitHub](https://github.com/sebastienrousseau/iceunit/blob/main/scripts/03-optimise.sh).

</div>

<p class="verified-on"><span class="verified-icon" aria-hidden="true">✓</span> Verified on <time datetime="2026-12-29">29 December 2026</time> · MacBook Air 2020 · CachyOS 6.19.x-cachyos</p>
