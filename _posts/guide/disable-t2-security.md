---
title: "Disable T2 Security | CachyOS on MacBook Air 2020"
description: "Disable Apple T2 Startup Security and allow external boot from macOS Recovery on the MacBook Air 2020 before installing CachyOS."
keywords: "Disable T2 Security, CachyOS, MacBook Air 2020, T2"
author: "Sebastien Rousseau"
date: "2026-12-08"
layout: "guide"
language: "en-GB"
hreflang: "en"
locale: "en_GB"
url: "https://iceunit.com/guide/disable-t2-security/"
permalink: "https://iceunit.com/guide/disable-t2-security/"
name: "CachyOS on MacBook Air 2020"
short_name: "iceunit"
schema: "page"
schema_type: "TechArticle"
changefreq: "monthly"
headline: "Disable T2 Security"
item_pub_date: "Tue, 08 Dec 2026 08:00:00 +0000"
last_build_date: "Tue, 08 Dec 2026 08:00:00 +0000"
robots: "index, follow"
eyebrow: "Pre-Installation"
section: "Guide"
section_href: "/guide/introduction/"
prev_href: "/guide/hardware-status/"
prev_label: "Hardware Status"
next_href: "/guide/wifi-firmware/"
next_label: "Wi-Fi Firmware"
---
Before installing any non-Apple OS, you must lower the Startup Security level in macOS Recovery. The T2 chip enforces boot policy — without this step, Limine and CachyOS will not boot.

<div class="callout callout-warning" role="note">

**macOS required**

This step requires booting into macOS Recovery. If macOS has already been erased, you may need to restore it via Apple Configurator 2 first.

</div>

## Steps

### 1. Boot into macOS Recovery

Hold **⌘ + R** immediately when pressing the power button. Keep holding until you see the Apple logo or a spinning globe.

### 2. Open Startup Security Utility

From the menu bar: **Utilities → Startup Security Utility**

Authenticate with your admin password when prompted.

### 3. Set Security Policy

Under **Secure Boot**, select:
> **No Security** — Does not enforce any requirements on the bootable OS

Under **Allowed Boot Media**, select:
> **Allow booting from external or removable media**

### 4. Restart

Close the utility and restart normally. T2 will now allow booting unsigned OS loaders.

## What This Changes

| Setting | Before | After |
|---|---|---|
| Secure Boot | Full Security | No Security |
| External Boot | Not allowed | Allowed |

<div class="callout callout-info" role="note">

**About T2 and security**

Setting "No Security" disables Apple's Secure Boot enforcement only. The T2 chip continues to protect the Secure Enclave (Touch ID keys, encrypted storage keys at rest). Your data at rest is still protected by the T2 hardware encryption.

</div>

## Next Steps

→ Continue to [Wi-Fi Firmware](/guide/wifi-firmware/) — download firmware files before creating the USB, so they're ready during install.

<p class="verified-on"><span class="verified-icon" aria-hidden="true">✓</span> Verified on <time datetime="2026-04-01">1 April 2026</time> · MacBook Air 2020 · CachyOS 6.19.x-cachyos</p>
