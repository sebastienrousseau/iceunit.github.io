---
title: "05-desktop-base.sh | CachyOS on MacBook Air 2020"
description: "05-desktop-base.sh installs the Wayland desktop foundation: Niri, Dux Shell, greetd-tuigreet, iwd Wi-Fi, PipeWire, fonts, Bluetooth, and timers."
keywords: "05-desktop-base.sh, Niri, Dux Shell, greetd, CachyOS, MacBook Air 2020, T2"
date: "2026-12-29"
layout: "doc"
language: "en-GB"
locale: "en_GB"
url: "https://iceunit.com/workstation/05-desktop-base/"
permalink: "https://iceunit.com/workstation/05-desktop-base/"
schema: "page"
schema_type: "WebPage"
changefreq: "monthly"
headline: "05-desktop-base.sh"
item_pub_date: "Tue, 29 Dec 2026 08:00:00 +0000"
last_build_date: "Tue, 29 Dec 2026 08:00:00 +0000"
robots: "index, follow"
eyebrow: "Workstation"
section: "Workstation"
section_href: "/workstation/overview/"
prev_href: "/workstation/overview/"
prev_label: "Overview"
next_href: "/workstation/00-ai-dev-workstation/"
next_label: "00 · AI Dev Stack"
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
side_label: "Workstation pages"
side_1_h: "Workstation"
side_1_1_label: "Overview"
side_1_1_url: "/workstation/overview/"
side_1_2_label: "05 · Desktop Base"
side_1_2_url: "/workstation/05-desktop-base/"
side_1_3_label: "00 · AI Dev Stack"
side_1_3_url: "/workstation/00-ai-dev-workstation/"
side_1_4_label: "10 · Niri & Dux Shell"
side_1_4_url: "/workstation/10-niri-setup/"
side_1_5_label: "20 · DevOps Tools"
side_1_5_url: "/workstation/20-devops-tools/"
side_1_6_label: "30 · Security Tools"
side_1_6_url: "/workstation/30-security-tools/"
side_1_7_label: "40 · Dotfiles Link"
side_1_7_url: "/workstation/40-dotfiles-link/"
side_1_8_label: "50 · Mise Plugins"
side_1_8_url: "/workstation/50-mise-plugins/"
nav_1_cur: ""
nav_2_cur: ""
nav_3_cur: " aria-current=\"true\""
nav_4_cur: ""
nav_5_cur: ""
side_1_1_cur: ""
side_1_2_cur: " aria-current=\"page\""
side_1_3_cur: ""
side_1_4_cur: ""
side_1_5_cur: ""
side_1_6_cur: ""
side_1_7_cur: ""
side_1_8_cur: ""
---
**Status: Recommended (Core Profile)**

Installs and enables the complete Wayland desktop foundation for the MacBook Air 2020 (`MacBookAir9,1`) in a single batched `pacman` transaction using packages from official Arch and CachyOS `extra` repositories.

## Usage

```bash
sudo bash workstation/05-desktop-base.sh [--dry-run] [--yes] [--help]
```

| Flag | Description |
|---|---|
| `--dry-run` | Preview all actions without modifying the system |
| `--yes` | Run non-interactively (used by `install.sh` and the Go TUI installer) |
| `--help` | Show usage information and exit |

## What It Does

1. **Single-Batch Niri + Dux Shell Stack**: installs `niri`, `dux-shell` (`dms`), `xwayland-satellite`, `xorg-xwayland`, `greetd`, `greetd-tuigreet`, `xdg-desktop-portal`, `xdg-desktop-portal-gnome`, `xdg-desktop-portal-gtk`, `gnome-keyring`, `libsecret`, `wl-clipboard`, `cliphist`, `wtype`, `brightnessctl`, `matugen`, `cava`, `qt6-multimedia-ffmpeg`, and `qt6ct`.
2. **NetworkManager + `iwd` Backend**: installs `networkmanager` and `iwd`, writes `/etc/NetworkManager/conf.d/wifi_backend.conf` (`wifi.backend=iwd` for Broadcom `BCM4377b` 5 GHz stability), and enables both services.
3. **Audio Stack (PipeWire)**: installs `pipewire`, `pipewire-pulse`, and `wireplumber`.
4. **XDG Directories & Backlight Permissions**: runs `xdg-user-dirs-update` for the target desktop user and adds the user to the `video` and `input` groups so `brightnessctl` controls Retina and keyboard backlights without `sudo`.
5. **Fonts**: installs `noto-fonts`, `noto-fonts-emoji`, `ttf-dejavu`, `ttf-liberation`, and `ttf-jetbrains-mono-nerd`.
6. **Firmware Updates & Microcode**: installs and enables `fwupd.service` and `intel-ucode`.
7. **System Timers & Maintenance**: installs `pacman-contrib` and enables `fstrim.timer` and `paccache.timer`.
8. **Bluetooth**: installs `bluez` and `bluez-utils` and enables `bluetooth.service`.
9. **Greetd + Tuigreet & Lid Suspend**: disables conflicting display managers (`gdm`, `sddm`, `lightdm`, `ly`), configures `/etc/greetd/config.toml` to launch `niri-session` via `tuigreet`, configures `pam_gnome_keyring.so` in `/etc/pam.d/greetd`, sets `/etc/systemd/logind.conf.d/10-macbook-lid.conf` (`HandleLidSwitch=suspend`), and enables `greetd.service`.

## Files Modified

| Path | Purpose |
|---|---|
| `/etc/NetworkManager/conf.d/wifi_backend.conf` | Configures `iwd` as NetworkManager Wi-Fi backend |
| `/etc/greetd/config.toml` | Configures `tuigreet` launching `niri-session` |
| `/etc/pam.d/greetd` | Unlocks `gnome-keyring` automatically on login |
| `/etc/systemd/logind.conf.d/10-macbook-lid.conf` | Suspends on MacBook Air lid close |

<div class="callout callout-tip" role="note">

**Source**

View the full source on [GitHub](https://github.com/sebastienrousseau/iceunit/blob/main/workstation/05-desktop-base.sh).

</div>

<p class="verified-on"><span class="verified-icon" aria-hidden="true">✓</span> Verified on <time datetime="2026-12-29">29 December 2026</time> · MacBook Air 2020 · CachyOS 6.19.x-cachyos</p>
