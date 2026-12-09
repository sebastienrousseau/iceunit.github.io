---
title: "Wi-Fi Firmware | CachyOS on MacBook Air 2020"
description: "Install Broadcom BCM4377b Wi-Fi and Bluetooth firmware on the MacBook Air 2020 from the arch-mact2 mirror or macOS."
keywords: "Wi-Fi Firmware, CachyOS, MacBook Air 2020, T2"
date: "2026-12-08"
layout: "doc"
language: "en-GB"
locale: "en_GB"
url: "https://iceunit.com/guide/wifi-firmware/"
permalink: "https://iceunit.com/guide/wifi-firmware/"
schema: "page"
schema_type: "TechArticle"
changefreq: "monthly"
headline: "Wi-Fi Firmware"
item_pub_date: "Tue, 08 Dec 2026 08:00:00 +0000"
last_build_date: "Tue, 08 Dec 2026 08:00:00 +0000"
robots: "index, follow"
eyebrow: "Pre-Installation"
section: "Guide"
section_href: "/guide/introduction/"
prev_href: "/guide/disable-t2-security/"
prev_label: "Disable T2 Security"
next_href: "/guide/bootable-usb/"
next_label: "Create Bootable USB"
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
side_2_2_cur: " aria-current=\"page\""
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
The Broadcom BCM4377b requires proprietary firmware files that cannot be bundled with the kernel or redistributed. They must be sourced from macOS or from the arch-mact2 community mirror.

## Firmware Files Required

The MacBook Air 2020 uses board ID **fiji**. The following files must be present in `/lib/firmware/brcm/`:

| File | Purpose |
|---|---|
| `brcmfmac4377b3-pcie.apple,fiji.bin` | Main Wi-Fi firmware |
| `brcmfmac4377b3-pcie.apple,fiji.clm_blob` | Channel/regulatory data |
| `brcmfmac4377b3-pcie.apple,fiji.txcap_blob` | Transmit calibration |
| `brcmbt4377b3-apple,formosa.bin` | Bluetooth firmware |
| `brcmbt4377b3-apple,formosa.ptb` | Bluetooth calibration data |

## Option 1 — Install via Package (Recommended)

The `arch-mact2` mirror provides a `apple-bcm-firmware` package that contains firmware for all supported Apple Macs:

```bash
# The script handles this automatically
bash scripts/02-wifi-firmware.sh install-pkg
```

Or manually:
```bash
# Add the t2linux repo to /etc/pacman.conf first, then:
sudo pacman -Sy apple-bcm-firmware
```

## Option 2 — Extract from macOS

If you have access to a macOS partition (or Time Machine backup):

```bash
# macOS firmware location
/usr/share/firmware/wifi/

# Copy the relevant files
sudo cp /Volumes/Macintosh\ HD/usr/share/firmware/wifi/C-4377__s-B3/*.bin \
    /lib/firmware/brcm/

# Reload firmware
sudo modprobe -r brcmfmac && sudo modprobe brcmfmac
```

## Verifying Firmware is Loaded

```bash
# Check Wi-Fi device is recognised
ip link show | grep wlan

# Check for firmware errors in kernel log
sudo dmesg | grep -i brcmfmac | tail -20

# List Wi-Fi networks
nmcli device wifi list
```

Expected kernel log output (no errors):
```
brcmfmac: brcmf_fw_alloc_request: using brcm/brcmfmac4377b3-pcie.apple,fiji
brcmfmac 0000:01:00.0: Direct firmware load for brcm/... succeeded
```

## Backup and Restore

The `02-wifi-firmware.sh` script supports backup and restore to preserve your firmware across reinstalls:

```bash
# Backup current firmware to ~/.config/firmware-backup/brcm/
bash scripts/02-wifi-firmware.sh backup

# Restore from backup
bash scripts/02-wifi-firmware.sh restore
```

<p class="verified-on"><span class="verified-icon" aria-hidden="true">✓</span> Verified on <time datetime="2026-04-01">1 April 2026</time> · MacBook Air 2020 · CachyOS 6.19.x-cachyos</p>
