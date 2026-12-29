---
title: "Troubleshooting | CachyOS on MacBook Air 2020"
description: "Solutions for common MacBook Air 2020 CachyOS issues including thermal runaway, Wi-Fi, keyboard freeze, audio crackling, and boot failures."
keywords: "Troubleshooting, CachyOS, MacBook Air 2020, T2"
date: "2026-12-08"
layout: "doc"
language: "en-GB"
locale: "en_GB"
url: "https://iceunit.com/guide/troubleshooting/"
permalink: "https://iceunit.com/guide/troubleshooting/"
schema: "page"
schema_type: "TechArticle"
changefreq: "monthly"
headline: "Troubleshooting"
item_pub_date: "Tue, 08 Dec 2026 08:00:00 +0000"
last_build_date: "Tue, 08 Dec 2026 08:00:00 +0000"
robots: "index, follow"
eyebrow: "Reference"
section: "Guide"
section_href: "/guide/introduction/"
prev_href: "/guide/vault/"
prev_label: "Encrypted Code Vault"
next_href: "/guide/faq/"
next_label: "FAQ"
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
side_4_2_cur: ""
side_4_3_cur: ""
side_5_1_cur: " aria-current=\"page\""
side_5_2_cur: ""
---
## CPU Running at 100°C

**Symptom:** `sensors` shows Package id 0 at or near 100°C, fan spinning at ~2700 RPM.

**Cause:** `thermald` cannot find the fan at the expected `applesmc` path on this kernel.

**Fix:**
```bash
paru -S mbpfan
sudo bash scripts/01-thermal-setup.sh
```

See [Thermal Setup](/guide/thermal-setup/).

Emergency fan override while the script installs:
```bash
find /sys/devices/LNXSYSTM:00 -name "fan1_output"
# Use the path returned above
echo 1 | sudo tee <path>/fan1_manual
echo 8000 | sudo tee <path>/fan1_output
```

---

## Wi-Fi Not Working After Reinstall

**Cause:** Broadcom BCM4377b firmware is proprietary and not preserved across reinstalls.

**Fix:**
```bash
sudo bash scripts/02-wifi-firmware.sh install-pkg
```

See [Wi-Fi Firmware](/guide/wifi-firmware/).

---

## Keyboard / Trackpad Frozen After Wake

**Cause:** `apple_bce` or modular `t2bce` bridge driver needs re-initialisation after suspend/resume.

**Fix (immediate):**
```bash
# Legacy monolithic apple_bce kernels:
sudo modprobe -r apple_bce && sudo modprobe apple_bce

# Modern modular t2bce kernels:
sudo modprobe -r t2bce_vhci t2bce_audio && sudo modprobe t2bce_vhci t2bce_audio
```

**Fix (permanent):** Run `sudo bash scripts/03-optimise.sh --yes` which installs `macbook-suspend-fix.service` supporting both `apple_bce` and `t2bce` automatically on every resume. See [System Optimisation](/guide/optimisation/).

---

## Audio Crackling or Pops

**Cause:** Default PipeWire quantum buffer is too small for the apple-bce audio path.

**Fix:**
```bash
bash scripts/03-optimise.sh --audio-only
systemctl --user restart pipewire pipewire-pulse
```

See [System Optimisation](/guide/optimisation/) §4.

If audio device disappears entirely:
```bash
sudo modprobe -r snd_hda_intel apple_bce
sudo modprobe apple_bce snd_hda_intel
```

---

## Script Hangs After Starting

**Cause:** Running scripts from fish shell — glob patterns like `applesmc.*` cause fish to abort before bash even starts.

**Fix:** Always invoke scripts with `bash` explicitly:
```bash
sudo bash scripts/01-thermal-setup.sh   # ✅ correct
sudo scripts/01-thermal-setup.sh        # ❌ fish will try to interpret it
```

---

## Cannot Boot After Kernel Update

Hold **Space** at the Limine splash to access the snapshot menu and boot the last known good snapshot. Then:

```bash
# Check installed kernel
pacman -Q linux-cachyos

# Downgrade from cache if needed
sudo pacman -U /var/cache/pacman/pkg/linux-cachyos-*.pkg.tar.zst
```

---

## macOS Won't Boot

```bash
# Check boot order
sudo efibootmgr

# Force macOS on next boot only
sudo efibootmgr -n 0080
```

---

## Vault Won't Mount

```bash
# Check if image exists
ls -lh ~/.vault.img

# Check if already open
ls /dev/mapper/code_vault

# Manual open and mount
sudo cryptsetup open ~/.vault.img code_vault
sudo mount /dev/mapper/code_vault ~/Code
sudo chown $USER:$USER ~/Code
```

See [Encrypted Code Vault](/guide/vault/).

<p class="verified-on"><span class="verified-icon" aria-hidden="true">✓</span> Verified on <time datetime="2026-04-01">1 April 2026</time> · MacBook Air 2020 · CachyOS 6.19.x-cachyos</p>
