---
title: "Running the Installer | CachyOS on MacBook Air 2020"
description: "Minimal CachyOS + Niri + Dux Shell installation on the MacBook Air 2020 using Calamares, Limine, and the zero-prerequisite Iceunit installer."
keywords: "Running the Installer, Minimal CachyOS, Niri, Dux Shell, MacBook Air 2020, T2"
date: "2026-12-29"
layout: "doc"
language: "en-GB"
locale: "en_GB"
url: "https://iceunit.com/guide/installation/"
permalink: "https://iceunit.com/guide/installation/"
schema: "page"
schema_type: "TechArticle"
changefreq: "monthly"
headline: "Running the Installer"
item_pub_date: "Tue, 29 Dec 2026 08:00:00 +0000"
last_build_date: "Tue, 29 Dec 2026 08:00:00 +0000"
robots: "index, follow"
eyebrow: "Installation"
section: "Guide"
section_href: "/guide/introduction/"
prev_href: "/guide/partition-layout/"
prev_label: "Partition Layout"
next_href: "/guide/bootloader/"
next_label: "Bootloader: Limine"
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
side_3_1_cur: " aria-current=\"page\""
side_3_2_cur: ""
side_4_1_cur: ""
side_4_2_cur: ""
side_4_3_cur: ""
side_5_1_cur: ""
side_5_2_cur: ""
---
Install CachyOS with the **bare minimum headless baseline** so zero conflicting display managers, panels, or desktop packages are present, then let `iceunit` provision the complete **Niri + Dux Shell** environment in one command.

## 1. Pre-Flight Wi-Fi in the CachyOS Live USB

Before launching Calamares in the CachyOS live USB, load your cached Broadcom `BCM4377b` Wi-Fi firmware from the Apple EFI partition and switch NetworkManager to `iwd` (or use iPhone/Android USB tethering, and `iceunit` will download and SHA-256 verify the firmware automatically on first boot):

```bash
# If you copied iceunit onto your USB stick, one command activates live Wi-Fi:
sudo bash scripts/02-wifi-firmware.sh live-iso

# Or extract directly from the cached Apple EFI partition:
sudo mkdir -p /tmp/apple-wifi-efi
sudo mount /dev/nvme0n1p1 /tmp/apple-wifi-efi
sudo bash /tmp/apple-wifi-efi/firmware.sh get_from_efi
sudo umount /tmp/apple-wifi-efi
printf '[device]\nwifi.backend=iwd\n' | sudo tee /etc/NetworkManager/conf.d/wifi_backend.conf
sudo systemctl restart NetworkManager
```

Connect to your Wi-Fi network from the live tray before launching the installer.

## 2. Exact Minimum Selections in CachyOS Calamares

Open **CachyOS Hello -> Launch Installer** and select **only** these minimal options:

| Installer Screen | Exact Selection | Why |
|---|---|---|
| **Bootloader Prompt** | **`Limine`** | Required for `/etc/kernel/cmdline` management and automatic BTRFS snapshot boot entries (`limine-snapper-sync`). |
| **Desktop Environment** | **`No Desktop`** (headless TTY) | Prevents Calamares from installing GDM, SDDM, Plasma, or Waybar conflicts; `iceunit` provisions Niri + Dux Shell + `greetd-tuigreet`. |
| **Packages** | Default **`linux-cachyos`** base | `chwd` applies the `macbook-t2` profile and 15.4 GB `zstd` ZRAM automatically. Leave optional desktop/gaming groups unchecked. |
| **Partitions** | **`Manual Partitioning`** | Leave Apple's 300 MB `nvme0n1p1` unmounted (**Keep**). In Free Space create: **1)** `4096 MiB` `FAT32` at `/boot` (`boot` flag), and **2)** rest as `btrfs` at `/`. |
| **Users** | Lowercase user, **Autologin OFF** | Keep *"Log in automatically"* **unchecked** so `greetd` + `tuigreet` unlocks `gnome-keyring` via PAM on login. |

<div class="callout callout-warning" role="note">

**Do not format Apple's EFI partition**

Apple's original 300 MB EFI partition (`nvme0n1p1`) contains T2 and macOS boot firmware. Always leave it unformatted (see [Partition Layout](/guide/partition-layout/)).

</div>

## 3. First TTY Boot & One-Command Iceunit Setup

Reboot into CachyOS **TTY1**, log in (`nmtui` connects Wi-Fi if needed), and run:

```bash
sudo pacman -Sy --needed git
git clone https://github.com/sebastienrousseau/iceunit.git ~/iceunit
cd ~/iceunit

# Full developer workstation (T2 hardware + Niri + Dux Shell + Apps/AI/DevOps/Security):
bash install.sh

# Or minimal laptop desktop (core T2 hardware + Niri + Dux Shell + greetd only):
bash install.sh --minimal
```

<figure class="banner-figure">
  <img src="https://cloudcdn.pro/iceunit/v1/images/demo-0.0.3.gif" width="1200" height="640" alt="Terminal recording of iceunit 0.0.3 running bash install.sh --minimal on MacBookAir9,1 with live Bubble Tea progress bar and post-install health audit" loading="lazy" />
  <figcaption><strong>Interactive TUI walkthrough: running <code>bash install.sh --minimal</code> and the post-install T2 health audit</strong></figcaption>
</figure>

`install.sh` automatically elevates via `sudo`, bootstraps `go` and `make`, runs [Thermal Setup](/guide/thermal-setup/) immediately after core package sync, auto-heals missing Wi-Fi firmware, tunes BTRFS `/etc/fstab`, deploys and validates [Niri + Dux Shell](/workstation/10-niri-setup/), runs the [System Health Audit](/scripts/99-verify-install/), and prompts you to `sudo reboot` into **`tuigreet` -> Niri + Dux Shell**:

- **`⌘ + Space`**: Dux Shell Spotlight launcher
- **`⌘ + Return`**: Ghostty terminal (pre-configured for Retina + JetBrainsMono Nerd Font)
- **`⌘ + ,`**: Dux Shell Settings (Material 3 dynamic themes, displays, audio, `tlp-pd` power profiles)

To create your optional passphrase-protected LUKS2 `~/Code` vault at any time later:

```bash
cd ~/iceunit && make vault
```

<p class="verified-on"><span class="verified-icon" aria-hidden="true">✓</span> Verified on <time datetime="2026-12-29">29 December 2026</time> · MacBook Air 2020 · CachyOS 6.19.x-cachyos</p>
