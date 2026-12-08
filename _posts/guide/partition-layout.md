---
title: "Partition Layout | CachyOS on MacBook Air 2020"
description: "Partition layout, BTRFS subvolumes, mount options, and ZRAM swap for CachyOS on the MacBook Air 2020, dual-booting with macOS."
keywords: "Partition Layout, CachyOS, MacBook Air 2020, T2"
author: "Sebastien Rousseau"
date: "2026-12-08"
layout: "guide"
language: "en-GB"
hreflang: "en"
locale: "en_GB"
url: "https://iceunit.com/guide/partition-layout/"
permalink: "https://iceunit.com/guide/partition-layout/"
name: "CachyOS on MacBook Air 2020"
short_name: "iceunit"
schema: "page"
schema_type: "TechArticle"
changefreq: "monthly"
headline: "Partition Layout"
item_pub_date: "Tue, 08 Dec 2026 08:00:00 +0000"
last_build_date: "Tue, 08 Dec 2026 08:00:00 +0000"
robots: "index, follow"
eyebrow: "Pre-Installation"
section: "Guide"
section_href: "/guide/introduction/"
prev_href: "/guide/bootable-usb/"
prev_label: "Create Bootable USB"
next_href: "/guide/installation/"
next_label: "Running the Installer"
---
## Recommended Layout

This is the layout used on the reference system (dual-boot with macOS):

| Partition | Size | Filesystem | Mount | Purpose |
|---|---|---|---|---|
| `nvme0n1p1` | 300 MB | FAT32 | `/boot` | EFI System Partition (shared with macOS) |
| `nvme0n1p2` | Remaining | BTRFS | `/` | CachyOS root |

<div class="callout callout-info" role="note">

**Single macOS EFI partition**

The MacBook Air 2020 uses a single EFI partition shared between macOS and Linux bootloaders. Limine installs its EFI binary alongside the Apple one — they coexist safely.

</div>

## BTRFS Subvolumes

The CachyOS installer creates the following BTRFS subvolume layout by default:

```
nvme0n1p2 (BTRFS pool)
├── @           → /
├── @home       → /home
├── @pkg        → /var/cache/pacman/pkg
├── @log        → /var/log
└── @snapshots  → /.snapshots
```

## Recommended Mount Options

After install, update `/etc/fstab` BTRFS entries to use these options for better performance on NVMe:

```
UUID=<uuid>  /  btrfs  noatime,compress=zstd:1,space_cache=v2,discard=async,subvol=@  0 0
```

Key options explained:
- `noatime` — don't write file access times (significant NVMe write reduction)
- `compress=zstd:1` — transparent compression, level 1 (fast, good ratio)
- `space_cache=v2` — faster free-space lookup
- `discard=async` — asynchronous TRIM (much lower latency than `discard=sync`)

## ZRAM Swap

The reference system uses ZRAM instead of a swap partition:

```
/dev/zram0   15.4G   zstd compression
```

No swap partition is needed. ZRAM is configured automatically by `zram-generator`. Verify:

```bash
zramctl
swapon --show
```

<p class="verified-on"><span class="verified-icon" aria-hidden="true">✓</span> Verified on <time datetime="2026-04-01">1 April 2026</time> · MacBook Air 2020 · CachyOS 6.19.x-cachyos</p>
