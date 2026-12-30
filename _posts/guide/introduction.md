---
title: "Introduction | CachyOS on MacBook Air 2020"
description: "Overview of CachyOS, Niri, and Dux Shell on the 2020 Intel T2 MacBook Air with automated thermal, Wi-Fi firmware, and dual T2 bridge fixes."
keywords: "Introduction, CachyOS, Niri, Dux Shell, MacBook Air 2020, T2"
date: "2026-12-29"
layout: "doc"
language: "en-GB"
locale: "en_GB"
url: "https://iceunit.com/guide/introduction/"
permalink: "https://iceunit.com/guide/introduction/"
schema: "page"
schema_type: "TechArticle"
changefreq: "monthly"
headline: "Introduction"
item_pub_date: "Tue, 29 Dec 2026 08:00:00 +0000"
last_build_date: "Tue, 29 Dec 2026 08:00:00 +0000"
robots: "index, follow"
eyebrow: "Getting Started"
section: "Guide"
section_href: "/guide/introduction/"
prev_href: "/"
prev_label: "Home"
next_href: "/guide/hardware/"
next_label: "Hardware Specifications"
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
side_1_1_cur: " aria-current=\"page\""
side_1_2_cur: ""
side_1_3_cur: ""
side_2_1_cur: ""
side_2_2_cur: ""
side_2_3_cur: ""
side_2_4_cur: ""
side_3_1_cur: ""
side_3_2_cur: ""
side_4_1_cur: ""
side_4_2_cur: ""
side_4_3_cur: ""
side_5_1_cur: ""
side_5_2_cur: ""
---
This guide documents a complete, field-tested installation and optimisation of [CachyOS](https://cachyos.org) with the [Niri](https://github.com/YaLTeR/niri) scrollable-tiling Wayland compositor and [Dux Shell (`dux-shell`)](https://duxlabs.dev) on the **2020 Intel MacBook Air (`MacBookAir9,1`)**.

## What is CachyOS + Iceunit?

CachyOS is an Arch Linux-based distribution built for low-latency performance with the BORE scheduler, LTO-compiled `x86-64-v3` packages for Intel Ice Lake, and built-in Apple T2 kernel drivers (`apple_bce` and modular `t2bce`).

`iceunit` automates every `MacBookAir9,1`-specific hardware quirk and provisions a lightweight (~550 MB idle RAM) Retina `1.6x` **Niri + Dux Shell + `greetd-tuigreet`** Wayland workstation from a clean minimal CachyOS TTY installation.

## Real-World T2 Quirks Solved Automatically

- **ACPI Fan Path (`APP0001:00`)**: `01-thermal-setup.sh` runs immediately second during setup, configuring `mbpfan`, disabling conflicting `t2fanrd`, and capping `thermald` to Intel RAPL.
- **Broadcom `BCM4377b` 5 GHz Stability**: `02-wifi-firmware.sh` caches, recovers, and SHA-256 verifies Apple's `fiji` firmware blobs while configuring `brcmfmac` (`feature_disable=0x82000`) and NetworkManager's `iwd` backend.
- **Dual `apple_bce` & `t2bce` Kernel Bridge**: Preflight checks, `macbook-suspend-fix.service`, periodic maintenance, and `99-verify-install.sh` support both monolithic and split T2 drivers.
- **D-Bus Power Profiles Without USB Freeze**: `03-optimise.sh` pairs `tlp` (`USB_AUTOSUSPEND=0`) with `tlp-pd` so Dux Shell Control Center switches power profiles without freezing the T2 keyboard or trackpad.

## System Overview

| Component | Detail |
|---|---|
| **Model** | Apple MacBook Air 2020 (`MacBookAir9,1`) |
| **CPU** | Intel Core `i5-1030NG7` @ 1.10 GHz (Ice Lake) |
| **Desktop & Shell** | Niri + Dux Shell (`dux-shell`) + `greetd-tuigreet` (`2560x1600` @ `1.6x`) |
| **Kernel** | `6.19.x-cachyos` (`apple_bce` / `t2bce`) |
| **Bootloader** | Limine + `limine-snapper-sync` |
| **Audio** | PipeWire `48 kHz` (`quantum=1024`) via T2 audio bridge |
| **Swap** | ZRAM 15.4 GB (`zstd`) |

## Quick Start

From a fresh headless CachyOS TTY install, one command provisions and verifies the entire laptop:

<div class="callout callout-warning" role="note">

**Thermal safety is automatic**

`bash install.sh` runs `01-thermal-setup.sh` immediately after core package sync so active `mbpfan` cooling protects your CPU during the rest of setup.

</div>

```bash
sudo pacman -Sy --needed git
git clone https://github.com/sebastienrousseau/iceunit.git ~/iceunit
cd ~/iceunit

# Full workstation (T2 hardware + Niri + Dux Shell + AI/DevOps/Apps + Firewall):
bash install.sh

# Or minimal desktop (core T2 hardware + Niri + Dux Shell + greetd only):
bash install.sh --minimal
```

Starting from macOS? Begin with [Disable T2 Security](/guide/disable-t2-security/) and [Running the Installer](/guide/installation/).

<p class="verified-on"><span class="verified-icon" aria-hidden="true">✓</span> Verified on <time datetime="2026-12-29">29 December 2026</time> · MacBook Air 2020 · CachyOS 6.19.x-cachyos</p>
