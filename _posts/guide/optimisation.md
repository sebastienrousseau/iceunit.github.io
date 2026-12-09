---
title: "System Optimisation | CachyOS on MacBook Air 2020"
description: "Post-install optimisation for the MacBook Air 2020 with kernel parameters, TLP, PipeWire audio, sysctl tuning, and suspend fix."
keywords: "System Optimisation, CachyOS, MacBook Air 2020, T2"
date: "2026-12-08"
layout: "doc"
language: "en-GB"
locale: "en_GB"
url: "https://iceunit.com/guide/optimisation/"
permalink: "https://iceunit.com/guide/optimisation/"
schema: "page"
schema_type: "TechArticle"
changefreq: "monthly"
headline: "System Optimisation"
item_pub_date: "Tue, 08 Dec 2026 08:00:00 +0000"
last_build_date: "Tue, 08 Dec 2026 08:00:00 +0000"
robots: "index, follow"
eyebrow: "Post-Installation"
section: "Guide"
section_href: "/guide/introduction/"
prev_href: "/guide/thermal-setup/"
prev_label: "Thermal Setup"
next_href: "/guide/vault/"
next_label: "Encrypted Code Vault"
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
side_label: "Guide pages"
side_1_h: "Getting Started"
side_1_1_label: "Introduction"
side_1_1_url: "/guide/introduction/"
side_1_2_label: "Hardware Specifications"
side_1_2_url: "/guide/hardware/"
side_1_3_label: "Hardware Status"
side_1_3_url: "/guide/hardware-status/"
side_2_h: "Pre-Installation"
side_2_1_label: "Disable T2 Security"
side_2_1_url: "/guide/disable-t2-security/"
side_2_2_label: "Wi-Fi Firmware"
side_2_2_url: "/guide/wifi-firmware/"
side_2_3_label: "Create Bootable USB"
side_2_3_url: "/guide/bootable-usb/"
side_2_4_label: "Partition Layout"
side_2_4_url: "/guide/partition-layout/"
side_3_h: "Installation"
side_3_1_label: "Running the Installer"
side_3_1_url: "/guide/installation/"
side_3_2_label: "Bootloader: Limine"
side_3_2_url: "/guide/bootloader/"
side_4_h: "Post-Installation"
side_4_1_label: "Thermal Setup"
side_4_1_url: "/guide/thermal-setup/"
side_4_2_label: "System Optimisation"
side_4_2_url: "/guide/optimisation/"
side_4_3_label: "Encrypted Code Vault"
side_4_3_url: "/guide/vault/"
side_5_h: "Reference"
side_5_1_label: "Troubleshooting"
side_5_1_url: "/guide/troubleshooting/"
side_5_2_label: "FAQ"
side_5_2_url: "/guide/faq/"
nav_1_cur: " aria-current=\"true\""
nav_2_cur: ""
nav_3_cur: ""
nav_4_cur: ""
nav_5_cur: ""
side_1_1_cur: ""
side_1_2_cur: ""
side_1_3_cur: ""
side_2_1_cur: ""
side_2_2_cur: ""
side_2_3_cur: ""
side_2_4_cur: ""
side_3_1_cur: ""
side_3_2_cur: ""
side_4_1_cur: ""
side_4_2_cur: " aria-current=\"page\""
side_4_3_cur: ""
side_5_1_cur: ""
side_5_2_cur: ""
---
The `03-optimise.sh` script applies post-install optimisations specific to the MacBook Air 2020 running CachyOS. It can be run as root for full system tuning, or as a normal user for audio-only configuration.

## Running

The optimisation script is now included in the unified interactive installer. You can run everything at once with:

```bash
make install
```

If you prefer to run it individually:

```bash
# Full optimisation (kernel, TLP, BTRFS, sleep, packages)
sudo bash scripts/03-optimise.sh

# Audio fix only (no root required)
bash scripts/03-optimise.sh --audio-only
systemctl --user restart pipewire pipewire-pulse
```

## What the Script Does

### 1. Kernel Parameters

Adds the following to `/etc/kernel/cmdline` (read by `limine-entry-tool`):

| Parameter | Purpose |
|---|---|
| `intel_idle.max_cstate=4` | Allow efficient C-states while avoiding audio pops |
| `snd_hda_intel.power_save=0` | Disable HDA power save for T2 audio stability |
| `mem_sleep_default=deep` | Use deep sleep (S3-equivalent) by default |

<div class="callout callout-info" role="note">

**Limine integration**

Do not edit `/boot/limine.conf` directly. The script updates `/etc/kernel/cmdline` and `limine-entry-tool` regenerates boot entries automatically on kernel updates.

</div>

### 2. sysctl Tuning

Writes `/etc/sysctl.d/99-macbook-air-2020.conf`:

| Setting | Value | Rationale |
|---|---|---|
| `vm.swappiness` | `133` | ZRAM is 15.4 GB — high value maximises compressed-RAM utilisation |
| `vm.vfs_cache_pressure` | `50` | Retain filesystem cache longer |
| `vm.dirty_writeback_centisecs` | `1500` | Balance NVMe wear with responsiveness for BTRFS |
| `vm.dirty_expire_centisecs` | `1500` | Match writeback interval |
| `net.core.netdev_max_backlog` | `4096` | Network performance |
| `net.ipv4.tcp_fastopen` | `3` | Enable TCP Fast Open (client + server) |
| `kernel.nmi_watchdog` | `0` | Reduce overhead (nowatchdog already in cmdline) |

### 3. TLP Power Management

Writes `/etc/tlp.d/10-macbook-air-2020.conf` with Ice Lake-specific settings:

- **CPU governor:** `performance` on AC, `powersave` on battery
- **CPU boost:** enabled on AC, disabled on battery
- **Wi-Fi power management:** disabled (BCM4377b disconnects under power management)
- **USB autosuspend:** disabled (`USB_AUTOSUSPEND=0`) for T2 BCE bridge stability
- **Sound power save:** disabled on both AC and battery (prevents T2 audio crackling)
- **PCIe ASPM:** `default` on AC, `powersupersave` on battery (managed per-device by TLP for 10-15% battery savings)

### 4. PipeWire Audio Fix

Writes `~/.config/pipewire/pipewire.conf.d/10-t2-macbook-audio.conf`:

```ini
context.properties = {
    default.clock.rate          = 48000
    default.clock.quantum       = 1024
    default.clock.min-quantum   = 256
    default.clock.max-quantum   = 2048
}
```

This increases the audio buffer to prevent xruns (crackling/pops) on the `apple-bce` audio path. The minimum quantum is 256 frames, not 1024 — this allows low-latency applications to request smaller buffers when needed.

### 5. BTRFS Mount Options

The script displays recommended mount options for `/etc/fstab` but does **not** edit fstab automatically (too risky). It applies `noatime` live via `mount -o remount`.

Recommended fstab options:
```
noatime,compress=zstd:1,space_cache=v2,discard=async
```

The root UUID is detected automatically via `findmnt`.

### 6. Suspend / Resume Fix

Installs `/etc/systemd/system/macbook-suspend-fix.service`:
- Runs on every resume from suspend
- Reloads the `apple-bce` module to restore keyboard/trackpad if they freeze after wake

<div class="callout callout-warning" role="note">

**Warning**

The service only reloads `apple-bce`. Wi-Fi (`brcmfmac`) is **not** reloaded by this service — it generally survives suspend without issues.

</div>

### 7. ZRAM Verification

Confirms that ZRAM is correctly configured (15.4 GB, zstd compression). No changes are made — CachyOS configures this during installation.

### 8. Power Profiles Daemon

Checks whether both TLP and `power-profiles-daemon` are active. If both are running, the script **warns about the conflict** and shows the commands to disable one or the other. It does not disable either service automatically — this is a manual decision.

### 9. Intel i915 GUC/HUC

Enables GPU firmware offloading by writing `options i915 enable_guc=3 enable_fbc=1` to `/etc/modprobe.d/i915.conf`. This offloads GuC (command submission) and HuC (video decode) to the GPU's own firmware, reducing CPU overhead on the Ice Lake Iris Plus.

### 10. RTC UTC Clock Sync

Sets the hardware clock to UTC via `timedatectl set-local-rtc 0`. This ensures correct time handling when dual-booting with macOS, which also expects UTC on modern versions.

## Execution Model

The script has two execution paths:

| Invocation | Sections Run |
|---|---|
| `sudo bash 03-optimise.sh` | Kernel params, sysctl, TLP, BTRFS, sleep, packages, ZRAM check, power profiles, then calls `--audio-only` as `$SUDO_USER` |
| `bash 03-optimise.sh --audio-only` | PipeWire audio config only (user-level, no root) |

Running without sudo applies only the audio fix, ZRAM check, and power profiles check.

<p class="verified-on"><span class="verified-icon" aria-hidden="true">✓</span> Verified on <time datetime="2026-04-01">1 April 2026</time> · MacBook Air 2020 · CachyOS 6.19.x-cachyos</p>
