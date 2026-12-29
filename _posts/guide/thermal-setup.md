---
title: "Thermal Setup | CachyOS on MacBook Air 2020"
description: "Fix MacBook Air 2020 thermal throttling on CachyOS by installing mbpfan for Apple SMC fan control via the APP0001:00 ACPI path."
keywords: "Thermal Setup, CachyOS, MacBook Air 2020, T2"
date: "2026-12-08"
layout: "doc"
language: "en-GB"
locale: "en_GB"
url: "https://iceunit.com/guide/thermal-setup/"
permalink: "https://iceunit.com/guide/thermal-setup/"
schema: "page"
schema_type: "TechArticle"
changefreq: "monthly"
headline: "Thermal Setup"
item_pub_date: "Tue, 08 Dec 2026 08:00:00 +0000"
last_build_date: "Tue, 08 Dec 2026 08:00:00 +0000"
robots: "index, follow"
eyebrow: "Post-Installation"
section: "Guide"
section_href: "/guide/introduction/"
prev_href: "/guide/bootloader/"
prev_label: "Bootloader: Limine"
next_href: "/guide/optimisation/"
next_label: "System Optimisation"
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
side_4_1_cur: " aria-current=\"page\""
side_4_2_cur: ""
side_4_3_cur: ""
side_5_1_cur: ""
side_5_2_cur: ""
---
<div class="callout callout-danger" role="note">

**Run this first**

Without intervention, the MacBook Air 2020 CPU can sustain **97–100°C** at near-idle fan speeds on CachyOS. This is not a minor issue — it risks hardware damage over time. Run `01-thermal-setup.sh` immediately after installing.

</div>

## Why This Happens

The default `thermald` configuration expects the fan to be at the traditional `applesmc` platform sysfs path. On the MacBook Air 2020 running kernel 6.19.x-cachyos, the fan is instead exposed via the **ACPI `APP0001:00` device**:

```
/sys/devices/LNXSYSTM:00/LNXSYBUS:00/PNP0A08:00/device:1c/APP0001:00/
```

`thermald` cannot find the fan at its expected path, so the fan stays near minimum speed (~2700 RPM) regardless of CPU temperature.

## The Fix: mbpfan

[mbpfan](https://github.com/linux-on-mac/mbpfan) reads Apple SMC sensors directly via `coretemp` and drives the fan independently of `thermald`. The `01-thermal-setup.sh` script:

1. Installs `mbpfan` via your AUR helper
2. Writes `/etc/mbpfan.conf` with the correct fan curve for this hardware
3. Writes `/etc/thermald/thermal-conf.xml` to restrict `thermald` to Intel RAPL power capping only (no fan control)
4. Enables and starts `mbpfan.service`

## Running the Script

This repository handles everything automatically through the interactive installer (`make install`), but if you want to run it manually:

```bash
# Install as your normal user first (AUR helpers cannot run as root)
paru -S mbpfan

# Then run the setup script
sudo bash scripts/01-thermal-setup.sh
```

## Fan Curve

| CPU Temperature | Fan Speed |
|---|---|
| Below 55°C | 2700 RPM (near-silent) |
| 55–70°C | Linear ramp to 4500 RPM |
| 70–80°C | Ramp to 6500 RPM |
| 80–85°C | 6500 → 8000 RPM |
| Above 85°C | 8000 RPM (maximum) |

## Monitoring

After running the script, monitor for 2 minutes:

```bash
watch -n 2 'sensors | grep -E "Package|fan1"'
```

Expected: temperatures should drop from 100°C to below 70°C within a few minutes at idle. Fan speed will rise to match load.

## Emergency Fan Override

If your CPU is critically hot before running the script:

```bash
# Find your fan sysfs path
find /sys/devices/LNXSYSTM:00 -name "fan1_output" 2>/dev/null

# Force fan to maximum (replace path with yours)
echo 1 | sudo tee /sys/devices/LNXSYSTM:00/LNXSYBUS:00/PNP0A08:00/device:1c/APP0001:00/fan1_manual
echo 8000 | sudo tee /sys/devices/LNXSYSTM:00/LNXSYBUS:00/PNP0A08:00/device:1c/APP0001:00/fan1_output

# Return to automatic control
echo 0 | sudo tee /sys/devices/LNXSYSTM:00/LNXSYBUS:00/PNP0A08:00/device:1c/APP0001:00/fan1_manual
```

## Verifying mbpfan is Running

```bash
systemctl status mbpfan
sudo journalctl -u mbpfan -n 30 --no-pager
```

<p class="verified-on"><span class="verified-icon" aria-hidden="true">✓</span> Verified on <time datetime="2026-04-01">1 April 2026</time> · MacBook Air 2020 · CachyOS 6.19.x-cachyos</p>
