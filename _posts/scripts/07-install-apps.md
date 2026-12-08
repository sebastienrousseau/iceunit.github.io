---
title: "07-install-apps.sh | CachyOS on MacBook Air 2020"
description: "07-install-apps.sh provisions a standard suite of common applications including browsers, media players, and system tools for CachyOS."
keywords: "07-install-apps.sh, CachyOS, MacBook Air 2020, T2"
author: "Sebastien Rousseau"
date: "2026-12-08"
layout: "scripts"
language: "en-GB"
hreflang: "en"
locale: "en_GB"
url: "https://iceunit.com/scripts/07-install-apps/"
permalink: "https://iceunit.com/scripts/07-install-apps/"
name: "CachyOS on MacBook Air 2020"
short_name: "iceunit"
schema: "page"
schema_type: "SoftwareSourceCode"
changefreq: "monthly"
headline: "07-install-apps.sh"
item_pub_date: "Tue, 08 Dec 2026 08:00:00 +0000"
last_build_date: "Tue, 08 Dec 2026 08:00:00 +0000"
robots: "index, follow"
eyebrow: "Core Scripts"
section: "Scripts"
section_href: "/scripts/overview/"
prev_href: "/scripts/06-unmount-vault/"
prev_label: "06 · Unmount Vault"
next_href: "/scripts/08-maintenance/"
next_label: "08 · Maintenance"
---
**Status: Recommended**

Provisions a standard suite of common applications for daily use. It is system-aware and uses AUR helpers (`paru` or `yay`) where necessary to install packages like Google Chrome.

## Usage

```bash
bash scripts/07-install-apps.sh [--dry-run] [--help]
```

| Flag | Description |
|---|---|
| `--dry-run` | Preview all actions without modifying the system |
| `--help` | Show usage information and exit |

## What It Does

1. **Smart Check** — uses `pacman -Qq` to identify which applications are already installed.
2. **Idempotent Skip** — if all apps are present, it exits immediately.
3. **AUR Helper Detection** — identifies if `paru` or `yay` is available to handle non-official packages.
4. **Surgical Install** — installs only the missing applications in a single transaction.

## Application Suite

The script manages the following standard applications:
- **Browsers**: `google-chrome`, `brave-bin`.
- **Media**: `vlc`, `loupe` (Image viewer).
- **Editor**: `zed`.
- **Terminal**: `ghostty`.
- **System**: `nautilus`, `virt-manager`, `extension-manager`, `gnome-screenshot`.
- **Office**: `libreoffice-fresh`.

## Prerequisites

- Internet connectivity.
- An AUR helper (`paru` recommended) for Chrome/Zed if they are not in your configured repositories.

<div class="callout callout-tip" role="note">

**Source**

View the full source on [GitHub](https://github.com/sebastienrousseau/iceunit/blob/main/scripts/07-install-apps.sh).

</div>

<p class="verified-on"><span class="verified-icon" aria-hidden="true">✓</span> Verified on <time datetime="2026-04-01">1 April 2026</time> · MacBook Air 2020 · CachyOS 6.19.x-cachyos</p>
