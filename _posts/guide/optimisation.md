---
title: "System Optimisation | CachyOS on MacBook Air 2020"
description: "Post-install tuning for the MacBook Air 2020: Ice Lake kernel params, TLP + tlp-pd D-Bus profiles, PipeWire audio, BTRFS fstab, and T2 resume."
keywords: "System Optimisation, TLP, tlp-pd, PipeWire, BTRFS, CachyOS, MacBook Air 2020, T2"
date: "2026-12-29"
layout: "doc"
language: "en-GB"
locale: "en_GB"
url: "https://iceunit.com/guide/optimisation/"
permalink: "https://iceunit.com/guide/optimisation/"
schema: "page"
schema_type: "TechArticle"
changefreq: "monthly"
headline: "System Optimisation"
item_pub_date: "Tue, 29 Dec 2026 08:00:00 +0000"
last_build_date: "Tue, 29 Dec 2026 08:00:00 +0000"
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
The [`03-optimise.sh`](/scripts/03-optimise/) module applies post-install kernel, power, audio, storage, and input optimisations calibrated for the 2020 Intel MacBook Air (`MacBookAir9,1`).

## Running

Included automatically in `bash install.sh`, or run standalone:

```bash
# Full system optimisation (with unattended fstab & tlp-pd setup)
sudo bash scripts/03-optimise.sh --yes

# Audio buffer config only (user-scoped, no root required)
bash scripts/03-optimise.sh --audio-only
systemctl --user restart pipewire pipewire-pulse
```

## What the Script Configures

### 1. Ice Lake & T2 Kernel Parameters (`/etc/kernel/cmdline`)

| Parameter | Purpose |
|---|---|
| `intel_idle.max_cstate=4` | Efficient C-states while preventing T2 audio DMA pops |
| `snd_hda_intel.power_save=0` | Disables HDA power gating for T2 audio stability |
| `mem_sleep_default=deep` | Selects S3-equivalent deep sleep by default |
| `intel_iommu=on` | Enables Intel VT-d DMA isolation required by the T2 PCIe bridge |
| `iommu=pt` | Pass-through IOMMU mode for low-overhead NVMe and Iris Plus GPU access |

<div class="callout callout-info" role="note">

**Limine integration**

`03-optimise.sh` updates `/etc/kernel/cmdline` and runs `limine-entry-tool` when installed so boot entries stay synchronised across kernel upgrades.

</div>

### 2. ZRAM & NVMe `sysctl` Rules (`/etc/sysctl.d/99-macbook-air-2020.conf`)

| Setting | Value | Rationale |
|---|---|---|
| `vm.swappiness` | `133` | Maximises 15.4 GB `zstd` ZRAM compressed-RAM utilisation |
| `vm.vfs_cache_pressure` | `50` | Retains directory/inode caches longer |
| `vm.dirty_writeback_centisecs` | `1500` | Balances responsiveness with Apple NVMe wear |
| `vm.dirty_expire_centisecs` | `1500` | Matches writeback interval |
| `net.core.netdev_max_backlog` | `4096` | Prevents packet drops on bursty Wi-Fi traffic |
| `net.ipv4.tcp_fastopen` | `3` | Enables TCP Fast Open for client and server sockets |
| `kernel.nmi_watchdog` | `0` | Eliminates periodic NMI interrupt overhead |

### 3. TLP + `tlp-pd` D-Bus Power Profiles

Writes `/etc/tlp.d/10-macbook-air-2020.conf` (`USB_AUTOSUSPEND=0` to prevent T2 VHCI keyboard freezes, Wi-Fi power save off, `PCIE_ASPM_ON_BAT=powersupersave`) and enables **`tlp-pd.service`** alongside `tlp.service` (masking conflicting standalone `power-profiles-daemon` in `--yes` mode). Dux Shell Control Center switches between Power Saver, Balanced, and Performance profiles directly over D-Bus.

### 4. PipeWire Audio Buffer (`10-t2-macbook-audio.conf`)

Writes `~/.config/pipewire/pipewire.conf.d/10-t2-macbook-audio.conf` for the desktop user (`48000 Hz`, `quantum=1024`, `min-quantum=256`, `max-quantum=2048`) to eliminate T2 audio xruns.

### 5. Automatic BTRFS `/etc/fstab` Tuning

Backs up `/etc/fstab` to `/etc/fstab.bak`, applies `noatime` live via `mount -o remount,noatime /`, and in `--yes` mode updates BTRFS entries automatically to include `noatime,compress=zstd:1,space_cache=v2,discard=async`.

### 6. Dual-Driver Suspend Service & Apple Media Keys

Installs `/etc/systemd/system/macbook-suspend-fix.service` supporting **both** `t2bce_vhci`/`t2bce_audio` and `apple-bce` on wake (never unloading `brcmfmac`), and writes `/etc/modprobe.d/hid_apple.conf` (`options hid_apple fnmode=1`) so brightness and media keys work without holding `Fn`.

### 7. Intel Iris Plus G7 Firmware Offload & UTC RTC

Writes `/etc/modprobe.d/i915.conf` (`options i915 enable_guc=3 enable_fbc=1`) and sets `timedatectl set-local-rtc 0` so dual-booting macOS never shifts system time.

<p class="verified-on"><span class="verified-icon" aria-hidden="true">✓</span> Verified on <time datetime="2026-12-29">29 December 2026</time> · MacBook Air 2020 · CachyOS 6.19.x-cachyos</p>
