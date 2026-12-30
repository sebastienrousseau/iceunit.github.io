---
title: "10-niri-setup.sh | CachyOS on MacBook Air 2020"
description: "10-niri-setup.sh configures Niri and Dux Shell on the MacBook Air 2020 with 1.6x Retina scaling, Force Touch gestures, Ghostty, and lid-close lock."
keywords: "10-niri-setup.sh, Niri, Dux Shell, dux-shell, CachyOS, MacBook Air 2020, T2"
date: "2026-12-29"
layout: "doc"
language: "en-GB"
locale: "en_GB"
url: "https://iceunit.com/workstation/10-niri-setup/"
permalink: "https://iceunit.com/workstation/10-niri-setup/"
schema: "page"
schema_type: "TechArticle"
changefreq: "monthly"
headline: "10-niri-setup.sh"
item_pub_date: "Tue, 29 Dec 2026 08:00:00 +0000"
last_build_date: "Tue, 29 Dec 2026 08:00:00 +0000"
robots: "index, follow"
eyebrow: "Workstation"
section: "Workstation"
section_href: "/workstation/overview/"
prev_href: "/workstation/00-ai-dev-workstation/"
prev_label: "00 · AI Dev Stack"
next_href: "/workstation/20-devops-tools/"
next_label: "20 · DevOps Tools"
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
side_1_2_cur: ""
side_1_3_cur: ""
side_1_4_cur: " aria-current=\"page\""
side_1_5_cur: ""
side_1_6_cur: ""
side_1_7_cur: ""
side_1_8_cur: ""
---
**Status: Recommended (Core Profile)**

Configures the **Niri** scrollable-tiling Wayland compositor, **Dux Shell (`dux-shell` / `dms`)**, native Wayland HiDPI environment variables, and **Ghostty** Retina defaults specifically for the 2020 Intel MacBook Air (`MacBookAir9,1`).

## Session Configuration Topology

*Fig 1: Niri and Dux Shell configuration graph deployed by 10-niri-setup.sh for the MacBookAir9,1 Retina panel.*

```mermaid
flowchart TD
    classDef script fill:#1E3A8A,stroke:#1D4ED8,stroke-width:2px,color:#FFFFFF
    classDef kdl fill:#065F46,stroke:#047857,stroke-width:2px,color:#FFFFFF
    classDef svc fill:#5B21B6,stroke:#6D28D9,stroke-width:2px,color:#FFFFFF

    S1["10-niri-setup.sh (resolves SUDO_USER home)"]:::script
    K1["~/.config/niri/config.kdl (Trackpad + Mod=Cmd + IPC binds)"]:::kdl
    K2["~/.config/niri/dms/outputs.kdl (eDP-1 2560x1600 @ 1.6x)"]:::kdl
    U1["niri.service.wants/dms.service (Dux Shell autostart)"]:::svc
    U2["environment.d + ghostty/config (Native Wayland Retina)"]:::svc

    S1 -->|writes & runs niri validate| K1
    S1 -->|preserves custom monitors| K2
    K1 -->|optional include| K2
    S1 -->|enables user units & HiDPI| U1
    S1 -->|configures toolkit flags| U2
```

**Color Legend**

| Swatch | Layer | Role |
|---|---|---|
| Deep Blue (`#1E3A8A`) | Provisioning Module | Resolves target desktop user via `SUDO_USER` and validates KDL syntax |
| Emerald (`#065F46`) | Niri KDL Configuration | Compositor inputs, `Command (⌘)` keybindings, and modular Dux Shell includes |
| Violet (`#5B21B6`) | User Session & HiDPI | Systemd `dms.service` link, `environment.d` Wayland flags, and Ghostty font defaults |

**Connector Legend**

| Connector | Meaning |
|---|---|
| `-->` (solid arrow) | File deployment, systemd user symlink, or KDL `include` relationship |

*Terms & units:* **KDL** = KDL Document Language used by Niri; **1.6x** = fractional scale mapping `2560x1600` physical pixels to a `1600x1000` logical workspace; **IPC** = `dms ipc call` commands controlling Dux Shell Spotlight, lock screen, and OSD overlays.

## Usage

```bash
# Via Makefile
make niri

# Direct invocation
bash workstation/10-niri-setup.sh [--dry-run] [--yes] [--force] [--help]
```

| Flag | Description |
|---|---|
| `--dry-run` | Preview all actions without modifying files |
| `--yes` | Non-interactive execution |
| `--force` | Back up and regenerate `config.kdl` and `dms/outputs.kdl` even if already managed by Iceunit |
| `--help` | Show usage information and exit |

## What It Does

1. **Retina Display Output (`~/.config/niri/dms/outputs.kdl`)**: configures internal panel `eDP-1` at native `2560x1600` with **`scale 1.6`** (`1600x1000` logical workspace). Storing the output block in `dms/outputs.kdl` lets Dux Shell Display Settings adjust external USB-C monitors without duplicate `output` definitions.
2. **MacBookAir9,1 Niri Config (`~/.config/niri/config.kdl`)**: backs up any stock `/etc/skel` configuration (`config.kdl.bak`, removing conflicting Waybar autostart) and writes the Iceunit configuration:
   - **Force Touch Trackpad**: `tap`, `dwt` (disable-while-typing), `natural-scroll`, `clickfinger`, `adaptive` acceleration.
   - **Modular Dux Shell Includes**: `optional=true` includes for `dms/colors.kdl`, `dms/layout.kdl`, `dms/alttab.kdl`, `dms/cursor.kdl`, `dms/outputs.kdl`, `dms/windowrules.kdl`, and `dms/binds.kdl`.
   - **Lid-Close Auto-Lock**: binds Niri `switch-events { lid-close }` to `dms ipc call lock lock`.
   - **Hardware Backlight & Audio**: routes volume, mic mute, and Retina brightness through `dms ipc call` (`allow-when-locked=true`), and drives the keyboard backlight (`smc::kbd_backlight` / `apple::kbd_backlight`) via `brightnessctl`.
3. **Systemd User Autostart & DMS Setup**: links `/usr/lib/systemd/user/dms.service` into `~/.config/systemd/user/niri.service.wants/dms.service` and runs `dms setup` when `dms` is installed.
4. **Native Wayland HiDPI & Ghostty Polish**: writes `~/.config/environment.d/10-iceunit-wayland.conf` (`ELECTRON_OZONE_PLATFORM_HINT=auto`, `MOZ_ENABLE_WAYLAND=1`, Qt6/GDK Wayland variables) and `~/.config/ghostty/config` (`JetBrainsMono Nerd Font`, Retina padding, Wayland decorations).
5. **Syntax Validation**: executes `niri validate -c ~/.config/niri/config.kdl` when `niri` is installed to guarantee a boot-clean session.

## Keybindings Reference (`Mod` = `Command ⌘`)

| Shortcut | Action |
|---|---|
| `⌘ + Return` | Launch `ghostty` terminal |
| `⌘ + Space` | Toggle Dux Shell Spotlight (`dms ipc call spotlight toggle`) |
| `⌘ + ,` | Toggle Dux Shell Settings (`dms ipc call settings toggle`) |
| `⌘ + Shift + V` | Toggle Clipboard History (`dms ipc call clipboard toggle`) |
| `⌘ + N` | Toggle Notification Center (`dms ipc call notifications toggle`) |
| `⌘ + Shift + C` | Toggle Control Center (`dms ipc call control-center toggle`) |
| `⌘ + Shift + P` | Toggle Power Menu (`dms ipc call powermenu toggle`) |
| `⌘ + Ctrl + Q` / `⌘ + Alt + L` | Lock screen (`dms ipc call lock lock`) |
| `⌘ + E` | Open `nautilus` file manager |
| `⌘ + Shift + 3` / `4` / `5` | Fullscreen, interactive region, or window screenshot |
| `⌘ + H/J/K/L` or Arrows | Focus columns left/right and windows/workspaces up/down |
| `⌘ + Shift + H/J/K/L` | Move columns and windows |
| `⌘ + 1..9` / `⌘ + Ctrl + 1..9` | Focus workspace `1..9` / Move column to workspace `1..9` |
| `⌘ + R` / `F` / `Shift + F` | Cycle column width / Maximise column / Fullscreen window |
| `⌘ + [` / `]` | Consume or expel window into/from column |
| `⌘ + O` | Toggle Niri Overview |
| `⌘ + Q` | Close focused window |

## Files Modified

| Path | Purpose |
|---|---|
| `~/.config/niri/config.kdl` | Primary Niri compositor configuration |
| `~/.config/niri/dms/outputs.kdl` | Retina `eDP-1` `2560x1600` @ `1.6x` output block |
| `~/.config/systemd/user/niri.service.wants/dms.service` | Autostarts Dux Shell with `niri-session` |
| `~/.config/environment.d/10-iceunit-wayland.conf` | Native Wayland HiDPI flags for Electron, Firefox, and Qt6 |
| `~/.config/ghostty/config` | Retina font and window defaults for Ghostty |

<div class="callout callout-tip" role="note">

**Source**

View the full source on [GitHub](https://github.com/sebastienrousseau/iceunit/blob/main/workstation/10-niri-setup.sh).

</div>

<p class="verified-on"><span class="verified-icon" aria-hidden="true">✓</span> Verified on <time datetime="2026-12-29">29 December 2026</time> · MacBook Air 2020 · CachyOS 6.19.x-cachyos</p>
