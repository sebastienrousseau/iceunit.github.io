---
title: "Introduction | CachyOS on MacBook Air 2020"
description: "Overview of CachyOS on the MacBook Air 2020 with field-tested solutions for thermal, Wi-Fi firmware, fish shell, and apple_bce issues."
keywords: "Introduction, CachyOS, MacBook Air 2020, T2"
author: "Sebastien Rousseau"
date: "2026-12-08"
layout: "guide"
language: "en-GB"
hreflang: "en"
locale: "en_GB"
url: "https://iceunit.com/guide/introduction/"
permalink: "https://iceunit.com/guide/introduction/"
name: "CachyOS on MacBook Air 2020"
short_name: "iceunit"
schema: "page"
schema_type: "TechArticle"
changefreq: "monthly"
headline: "Introduction"
item_pub_date: "Tue, 08 Dec 2026 08:00:00 +0000"
last_build_date: "Tue, 08 Dec 2026 08:00:00 +0000"
robots: "index, follow"
eyebrow: "Getting Started"
section: "Guide"
section_href: "/guide/introduction/"
prev_href: "/"
prev_label: "Home"
next_href: "/guide/hardware/"
next_label: "Hardware Specifications"
---
This guide documents a complete, field-tested installation and optimisation of [CachyOS](https://cachyos.org) on a **2020 Intel MacBook Air (MacBookAir9,1)**. Every configuration detail has been verified on a live running system.

## What is CachyOS?

CachyOS is an Arch Linux-based distribution built for performance. It ships with optimised kernels (BORE scheduler, LTO compilation, x86-64-v3 instruction sets), sensible defaults, and — since June 2024 — **official T2 MacBook support** built directly into the default kernel.

For Intel Macs reaching end-of-life from Apple's update support, CachyOS is an excellent way to keep your hardware fast, secure, and useful for years to come.

## Why This Guide?

The official CachyOS wiki covers T2 Macs generally. This guide is specific to the **MacBook Air 2020 (MacBookAir9,1)** and documents real-world issues you'll encounter that aren't covered elsewhere:

- The fan exposes itself via ACPI (`APP0001:00`), not the traditional `applesmc` platform path — this breaks the default `thermald` configuration
- The `apple_bce` module sometimes needs reloading after suspend — `modprobe -r apple_bce && modprobe apple_bce` restores keyboard/trackpad
- Glob patterns in scripts fail silently when called from **fish shell** via `sudo bash`
- `paru`/`yay` cannot be called via `sudo -u` inside a sudo session

All of these are fixed in this guide's scripts.

## System Overview

| Component | Detail |
|---|---|
| **Model** | Apple MacBook Air 2020 (MacBookAir9,1) |
| **CPU** | Intel Core i5-1030NG7 @ 1.10GHz (Ice Lake) |
| **Kernel** | 6.19.x-cachyos |
| **Bootloader** | Limine 10.8.2 |
| **Audio** | PipeWire 1.6.0 via apple_bce |
| **Swap** | ZRAM 15.4G (zstd) |

## Quick Start

If you're already running CachyOS, start here:

<div class="callout callout-warning" role="note">

**Run thermal setup first**

Your CPU can sustain 100°C at near-idle fan speeds without intervention. This is the first thing to fix.

</div>

```bash
# Run the unified interactive Bubble Tea installer (requires Go)
sudo make install
```

For a fresh install, start with [Disable T2 Security](/guide/disable-t2-security/).

<p class="verified-on"><span class="verified-icon" aria-hidden="true">✓</span> Verified on <time datetime="2026-04-01">1 April 2026</time> · MacBook Air 2020 · CachyOS 6.19.x-cachyos</p>
