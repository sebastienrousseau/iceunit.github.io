---
title: "Create Bootable USB | CachyOS on MacBook Air 2020"
description: "Create a bootable CachyOS USB, verify the ISO checksum, and boot the MacBook Air 2020 from external media using the Option key."
keywords: "Create Bootable USB, CachyOS, MacBook Air 2020, T2"
author: "Sebastien Rousseau"
date: "2026-12-08"
layout: "guide"
language: "en-GB"
hreflang: "en"
locale: "en_GB"
url: "https://iceunit.com/guide/bootable-usb/"
permalink: "https://iceunit.com/guide/bootable-usb/"
name: "CachyOS on MacBook Air 2020"
short_name: "iceunit"
schema: "page"
schema_type: "TechArticle"
changefreq: "monthly"
headline: "Create Bootable USB"
item_pub_date: "Tue, 08 Dec 2026 08:00:00 +0000"
last_build_date: "Tue, 08 Dec 2026 08:00:00 +0000"
robots: "index, follow"
eyebrow: "Pre-Installation"
section: "Guide"
section_href: "/guide/introduction/"
prev_href: "/guide/wifi-firmware/"
prev_label: "Wi-Fi Firmware"
next_href: "/guide/partition-layout/"
next_label: "Partition Layout"
---
## Download CachyOS

Download the latest ISO from the [CachyOS website](https://cachyos.org/download/).

Verify the checksum before writing:

```bash
sha256sum cachyos-*.iso
# Compare against the .sha256 file on the download page
```

## Write the ISO

### On Linux / macOS

```bash
# Find your USB drive device
lsblk   # Linux
diskutil list   # macOS

# Write (replace /dev/sdX or /dev/diskN with your device)
sudo dd if=cachyos-*.iso of=/dev/sdX bs=4M status=progress oflag=sync
```

<div class="callout callout-danger" role="note">

**Double-check the target device**

`dd` will overwrite anything at the target path without confirmation. Verify the device name with `lsblk` before running.

</div>

### On Windows

Use [Rufus](https://rufus.ie/) with:
- Partition scheme: **GPT**
- Target system: **UEFI (non CSM)**
- Write mode: **DD Image**

## Boot from USB

1. Insert the USB drive
2. Power on while holding **Option (⌥)**
3. Select the **EFI Boot** entry (yellow icon, typically labelled "EFI Boot")
4. CachyOS live environment will start

<div class="callout callout-tip" role="note">

**If no EFI Boot option appears**

Ensure Startup Security Utility is set to "No Security" and external media is allowed. See [Disable T2 Security](/guide/disable-t2-security/).

</div>

<p class="verified-on"><span class="verified-icon" aria-hidden="true">✓</span> Verified on <time datetime="2026-04-01">1 April 2026</time> · MacBook Air 2020 · CachyOS 6.19.x-cachyos</p>
