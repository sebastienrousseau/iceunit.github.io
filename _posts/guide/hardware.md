---
title: "Hardware Specifications | CachyOS on MacBook Air 2020"
description: "Hardware specifications for the MacBook Air 2020: Intel Ice Lake CPU, Apple T2 bridge (apple_bce and t2bce), BCM4377b Wi-Fi, and Niri Retina scaling."
keywords: "Hardware Specifications, MacBookAir9,1, CachyOS, MacBook Air 2020, T2, t2bce"
date: "2026-12-29"
layout: "doc"
language: "en-GB"
locale: "en_GB"
url: "https://iceunit.com/guide/hardware/"
permalink: "https://iceunit.com/guide/hardware/"
schema: "page"
schema_type: "TechArticle"
changefreq: "monthly"
headline: "Hardware Specifications"
item_pub_date: "Tue, 29 Dec 2026 08:00:00 +0000"
last_build_date: "Tue, 29 Dec 2026 08:00:00 +0000"
robots: "index, follow"
eyebrow: "Getting Started"
section: "Guide"
section_href: "/guide/introduction/"
prev_href: "/guide/introduction/"
prev_label: "Introduction"
next_href: "/guide/hardware-status/"
next_label: "Hardware Status"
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
side_1_2_cur: " aria-current=\"page\""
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
## Target Hardware

| Component | Specification | Driver / Module |
|---|---|---|
| **Model** | Apple MacBook Air 2020 (`MacBookAir9,1`) | Apple T2 platform |
| **CPU** | Intel Core `i5-1030NG7` @ 1.10 GHz (Ice Lake) | `intel_idle`, `intel_pstate` |
| **Graphics** | Intel Iris Plus Graphics G7 (Ice Lake) | `i915` (`enable_guc=3`) |
| **Security / Audio** | Apple T2 Bridge & Secure Enclave | `apple_bce` / `t2bce` |
| **Desktop / Shell** | Niri + Dux Shell (`dux-shell`) + `greetd-tuigreet` | Wayland (`eDP-1` `2560x1600` @ `1.6x`) |
| **Wi-Fi** | Broadcom `BCM4377b` (`fiji`) | `brcmfmac` (`feature_disable=0x82000`) + `iwd` |
| **Bluetooth** | Broadcom `BRCM4377` | `hci_bcm4377` |
| **Storage** | Apple NVMe (`nvme0n1`) | `nvme` + BTRFS `zstd:1` |
| **Bootloader** | Limine 10.8.2 | `limine-entry-tool` + `limine-snapper-sync` |
| **Audio** | Apple T2 Audio DSP | PipeWire `48 kHz` (`quantum=1024`) |
| **Swap** | ZRAM 15.4 GB (`zstd`) | `zram-generator` (`vm.swappiness=133`) |

## Key Hardware Notes

### Apple T2 Chip (`apple_bce` and `t2bce`)

The T2 is an ARM-based controller sitting between Linux and internal peripherals:

- **Keyboard and Force Touch trackpad**: exposed over a PCIe Virtual Host Controller Interface (`apple_bce` on older kernels, or `t2bce_core` + `t2bce_vhci` on newer modular CachyOS kernels).
- **Audio**: T2 acts as an audio DSP (`apple_bce` / `t2bce_audio`) backed by PipeWire and `apple-t2-audio-config`.
- **Storage**: the Apple NVMe controller sits behind the T2 and operates at native PCIe speed once Secure Boot is disabled.
- **Touch ID**: inaccessible from Linux because the T2 Secure Enclave exposes no public Linux interface.

### Fan / Thermal Path (`APP0001:00`)

On `MacBookAir9,1` running kernel `6.19.x-cachyos`, the fan is exposed via the **ACPI `APP0001:00` device** rather than the legacy `applesmc` platform path:

```text
/sys/devices/LNXSYSTM:00/LNXSYBUS:00/PNP0A08:00/device:1c/APP0001:00/
├── fan1_output   <- current fan speed (RPM)
├── fan1_min      <- minimum fan speed (2700 RPM)
└── fan1_max      <- maximum fan speed (8000 RPM)
```

Because `thermald` looks only at the legacy `applesmc` path, `iceunit` drives active fan curves with `mbpfan` while restricting `thermald` to Intel RAPL power capping (see [Thermal Setup](/guide/thermal-setup/)).

### Broadcom `BCM4377b` Wi-Fi Firmware

The `BCM4377b` (`fiji`) adapter requires Apple's proprietary firmware blobs (`brcmfmac4377b3-pcie.apple,fiji.*` and `brcmbt4377b3-apple,formosa.*`) plus the `feature_disable=0x82000` offload quirk and `iwd` backend. See [Wi-Fi Firmware](/guide/wifi-firmware/).

<p class="verified-on"><span class="verified-icon" aria-hidden="true">✓</span> Verified on <time datetime="2026-12-29">29 December 2026</time> · MacBook Air 2020 · CachyOS 6.19.x-cachyos</p>
