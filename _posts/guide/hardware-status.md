---
title: "Hardware Status | CachyOS on MacBook Air 2020"
description: "Compatibility table for all MacBook Air 2020 hardware on CachyOS including Wi-Fi, audio, trackpad, webcam, and Thunderbolt."
keywords: "Hardware Status, CachyOS, MacBook Air 2020, T2"
date: "2026-12-08"
layout: "doc"
language: "en-GB"
locale: "en_GB"
url: "https://iceunit.com/guide/hardware-status/"
permalink: "https://iceunit.com/guide/hardware-status/"
schema: "page"
schema_type: "TechArticle"
changefreq: "monthly"
headline: "Hardware Status"
item_pub_date: "Tue, 08 Dec 2026 08:00:00 +0000"
last_build_date: "Tue, 08 Dec 2026 08:00:00 +0000"
robots: "index, follow"
eyebrow: "Getting Started"
section: "Guide"
section_href: "/guide/introduction/"
prev_href: "/guide/hardware/"
prev_label: "Hardware Specifications"
next_href: "/guide/disable-t2-security/"
next_label: "Disable T2 Security"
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
side_1_3_cur: " aria-current=\"page\""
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
Current compatibility status on CachyOS kernel 6.19.x.

## Compatibility Table

| Hardware | Status | Notes |
|---|---|---|
| **Wi-Fi** (BCM4377b) | ✅ Working | `brcmfmac`, firmware in `/lib/firmware/brcm/` |
| **Bluetooth** (BRCM4377) | ✅ Working | `hci_bcm4377` |
| **Audio** (T2) | ✅ Working | `apple_bce` → PipeWire, speakers + mic |
| **Keyboard** | ✅ Working | Via `apple_bce` USB-over-PCIe |
| **Trackpad** | ✅ Working | Via `apple_bce`, gestures supported |
| **Touch ID** | ❌ Not supported | T2 Secure Enclave — no Linux access |
| **Graphics** (Iris Plus G7) | ✅ Working | `i915`, hardware acceleration available |
| **Display** | ✅ Working | Internal display at full resolution |
| **Webcam** | ⚠️ Partial | May need `apple_bce` updates; check `v4l2-ctl --list-devices` |
| **Sleep / Wake** | ⚠️ Mostly working | Run `01-thermal-setup.sh` and `03-optimise.sh` |
| **USB-C Charging** | ✅ Working | Both USB-C ports charge |
| **USB-C Data** | ✅ Working | Standard USB-C devices work |
| **Thunderbolt** | ⚠️ Limited | Basic USB-C works; TB-specific features may not |
| **NVMe** | ✅ Working | Full speed; async TRIM via `discard=async` |
| **Fan Control** | ✅ Working | Requires `mbpfan` — see [Thermal Setup](/guide/thermal-setup/) |
| **Brightness Keys** | ✅ Working | Standard kernel backlight control |
| **Volume Keys** | ✅ Working | Via `apple_bce` |
| **MagSafe / USB-C** | ✅ Working | Power delivery works on both ports |

## Known Issues

### Keyboard / Trackpad Freeze After Wake

Occasionally after suspend/resume, the keyboard and trackpad stop responding. This is caused by the `apple_bce` driver not cleanly reinitialising on wake.

**Fix:** The `macbook-suspend-fix.service` installed by `03-optimise.sh` reloads `apple_bce` automatically on every resume. Manual fix:

```bash
sudo modprobe -r apple_bce && sudo modprobe apple_bce
```

### Audio Crackling or Pops

The apple-bce audio driver can produce xruns (buffer underruns) with default PipeWire settings. The `03-optimise.sh` script applies a PipeWire config that increases the quantum buffer size to 1024 frames.

```bash
# Apply fix
bash scripts/03-optimise.sh --audio-only
systemctl --user restart pipewire pipewire-pulse
```

### Webcam

The FaceTime HD camera status varies by kernel version. Check:

```bash
v4l2-ctl --list-devices
```

If no device appears, it may not be supported in the current kernel version. Check the [t2linux wiki device support page](https://wiki.t2linux.org/state/) for camera status.

<p class="verified-on"><span class="verified-icon" aria-hidden="true">✓</span> Verified on <time datetime="2026-04-01">1 April 2026</time> · MacBook Air 2020 · CachyOS 6.19.x-cachyos</p>
