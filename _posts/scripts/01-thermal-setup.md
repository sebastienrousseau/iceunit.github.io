---
title: "01-thermal-setup.sh | CachyOS on MacBook Air 2020"
description: "01-thermal-setup.sh installs mbpfan with the correct fan curve for the MacBook Air 2020 Apple SMC, right after installing CachyOS."
keywords: "01-thermal-setup.sh, CachyOS, MacBook Air 2020, T2"
date: "2026-12-08"
layout: "doc"
language: "en-GB"
locale: "en_GB"
url: "https://iceunit.com/scripts/01-thermal-setup/"
permalink: "https://iceunit.com/scripts/01-thermal-setup/"
schema: "page"
schema_type: "SoftwareSourceCode"
changefreq: "monthly"
headline: "01-thermal-setup.sh"
item_pub_date: "Tue, 08 Dec 2026 08:00:00 +0000"
last_build_date: "Tue, 08 Dec 2026 08:00:00 +0000"
robots: "index, follow"
eyebrow: "Core Scripts"
section: "Scripts"
section_href: "/scripts/overview/"
prev_href: "/scripts/00-setup-vault/"
prev_label: "00 · Setup Vault"
next_href: "/scripts/02-wifi-firmware/"
next_label: "02 · Wi-Fi Firmware"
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
side_1_4_cur: " aria-current=\"page\""
side_1_5_cur: ""
side_1_6_cur: ""
side_1_7_cur: ""
side_1_8_cur: ""
side_1_9_cur: ""
side_1_10_cur: ""
side_1_11_cur: ""
side_1_12_cur: ""
---
**Status: Mandatory**

Installs and configures `mbpfan` for proper fan control on the MacBook Air 2020.
 Without this script, the default `thermald` configuration does not drive the Apple SMC fan correctly — the CPU can sustain 97-100 °C at near-minimum fan speed.

## Usage

```bash
sudo bash scripts/01-thermal-setup.sh [--dry-run] [--help]
```

Requires root. Run this **immediately** after installing CachyOS.

| Flag | Description |
|---|---|
| `--dry-run` | Preview all actions without modifying the system |
| `--help` | Show usage information and exit |

## What It Does

1. **Preflight** — locates the Apple SMC sysfs path (`applesmc` or `APP0001:00`), displays current temperatures and fan speed
2. **Install mbpfan** — installs from the AUR via `paru` or `yay` (runs as the invoking user, not root)
3. **Write config** — creates `/etc/mbpfan.conf` with the fan curve below
4. **Configure thermald** — writes `/etc/thermald/thermal-conf.xml` limiting thermald to Intel RAPL power capping only (no fan control)
5. **Enable services** — restarts `thermald` with the new config, enables and starts `mbpfan.service`
6. **Verify** — displays fan speed, service status, and current temperatures

## Fan Curve

| Temperature | Fan Speed | Behaviour |
|---|---|---|
| Below 55 °C | 2700 RPM | Near-silent idle |
| 55-70 °C | 2700-4500 RPM | Linear ramp (normal use) |
| 70-85 °C | 4500-6500 RPM | Aggressive ramp (heavy load) |
| Above 85 °C | 8000 RPM | Maximum (thermal protection) |

Hysteresis: fan speed does not reduce until the temperature drops 4 °C below the threshold (`temp_change_factor = 4`).

## Files Modified

| Path | Purpose |
|---|---|
| `/etc/mbpfan.conf` | Fan curve configuration |
| `/etc/thermald/thermal-conf.xml` | RAPL-only thermald config (no fan zones) |

## ACPI Path Detection

The script searches two locations for the Apple SMC fan interface:

1. `/sys/devices/platform/applesmc*` (standard path)
2. `/sys/devices/LNXSYSTM:00/.../APP0001:00` (ACPI namespace fallback)

If neither is found, `mbpfan` still works — it reads temperature via `coretemp` sensors and controls the fan through its own kernel interface.

## Prerequisites

- An AUR helper (`paru` or `yay`)
- `lm_sensors` (for the `sensors` verification command)

<div class="callout callout-tip" role="note">

**Source**

View the full source on [GitHub](https://github.com/sebastienrousseau/iceunit/blob/main/scripts/01-thermal-setup.sh).

</div>

<p class="verified-on"><span class="verified-icon" aria-hidden="true">✓</span> Verified on <time datetime="2026-04-01">1 April 2026</time> · MacBook Air 2020 · CachyOS 6.19.x-cachyos</p>
