---
title: "GNOME Productivity | CachyOS on MacBook Air 2020"
description: "10-gnome-productivity.sh optimises the GNOME desktop for productivity on CachyOS by disabling animations and setting focus-mode."
keywords: "GNOME Productivity, CachyOS, MacBook Air 2020, T2"
author: "Sebastien Rousseau"
date: "2026-12-08"
layout: "workstation"
language: "en-GB"
hreflang: "en"
locale: "en_GB"
url: "https://iceunit.com/workstation/10-gnome-productivity/"
permalink: "https://iceunit.com/workstation/10-gnome-productivity/"
name: "CachyOS on MacBook Air 2020"
short_name: "iceunit"
schema: "page"
schema_type: "WebPage"
changefreq: "monthly"
headline: "GNOME Productivity"
item_pub_date: "Tue, 08 Dec 2026 08:00:00 +0000"
last_build_date: "Tue, 08 Dec 2026 08:00:00 +0000"
robots: "index, follow"
eyebrow: "Workstation"
section: "Workstation"
section_href: "/workstation/overview/"
prev_href: "/workstation/00-ai-dev-workstation/"
prev_label: "00 · AI Dev Stack"
next_href: "/workstation/20-devops-tools/"
next_label: "20 · DevOps Tools"
---
**Status: Optional**

The `10-gnome-productivity.sh` script applies a set of productivity-focused GNOME shell tweaks to make the desktop experience faster and more efficient.

## Tweaks Applied

- **Animations**: Disables UI animations for an "instant" feel.
- **Focus Mode**: Sets focus-follows-mouse (sloppy) for faster window switching.
- **Workspaces**: Configures `Super + 1/2/3` shortcuts for instant workspace switching.
- **Terminal**: Maps `Super + Return` to launch the terminal.

## Running

```bash
# Run via make target
make gnome-productivity

# Or run individually
bash workstation/10-gnome-productivity.sh
```

## Note

This script uses `gsettings` and should be run as your normal user (the installer handles this automatically).

<div class="callout callout-tip" role="note">

**Source**

View the full source on [GitHub](https://github.com/sebastienrousseau/iceunit/blob/main/workstation/10-gnome-productivity.sh).

</div>

<p class="verified-on"><span class="verified-icon" aria-hidden="true">✓</span> Verified on <time datetime="2026-04-01">1 April 2026</time> · MacBook Air 2020 · CachyOS 6.19.x-cachyos</p>
