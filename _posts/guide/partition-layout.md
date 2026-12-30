---
title: "Partition Layout | CachyOS on MacBook Air 2020"
description: "Dual-boot partition layout, dedicated 4 GiB Limine boot ESP, BTRFS subvolumes, automatic fstab tuning, and ZRAM swap on the MacBook Air 2020."
keywords: "Partition Layout, BTRFS, Limine, CachyOS, MacBook Air 2020, T2"
date: "2026-12-29"
layout: "doc"
language: "en-GB"
locale: "en_GB"
url: "https://iceunit.com/guide/partition-layout/"
permalink: "https://iceunit.com/guide/partition-layout/"
schema: "page"
schema_type: "TechArticle"
changefreq: "monthly"
headline: "Partition Layout"
item_pub_date: "Tue, 29 Dec 2026 08:00:00 +0000"
last_build_date: "Tue, 29 Dec 2026 08:00:00 +0000"
robots: "index, follow"
eyebrow: "Pre-Installation"
section: "Guide"
section_href: "/guide/introduction/"
prev_href: "/guide/bootable-usb/"
prev_label: "Create Bootable USB"
next_href: "/guide/installation/"
next_label: "Running the Installer"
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
side_2_4_cur: " aria-current=\"page\""
side_3_1_cur: ""
side_3_2_cur: ""
side_4_1_cur: ""
side_4_2_cur: ""
side_4_3_cur: ""
side_5_1_cur: ""
side_5_2_cur: ""
---
## Recommended Dual-Boot Layout

Keep a 40-50 GB macOS partition so Apple BridgeOS / T2 firmware updates remain available, leave Apple's 300 MB EFI partition (`nvme0n1p1`) untouched, and carve out a dedicated `4096 MiB` FAT32 `/boot` partition for Limine kernels and snapshot entries:

| Partition | Size | Filesystem | Mount | Purpose |
|---|---|---|---|---|
| `nvme0n1p1` | ~300 MB | FAT32 | Unmounted (**Keep**) | Apple EFI & T2 firmware partition (never format) |
| `nvme0n1p2` | 40-50 GB+ | APFS | Unmounted (**Keep**) | macOS partition for future BridgeOS updates |
| `nvme0n1p3` | 4096 MiB | FAT32 (`boot` flag) | `/boot` | Dedicated Linux ESP for Limine & kernel images |
| `nvme0n1p4` | Remaining | BTRFS | `/` | CachyOS root subvolume pool |

<div class="callout callout-info" role="note">

**Shared EFI alternative**

If you already share `nvme0n1p1` (300 MB FAT32) mounted at `/boot` without formatting, Limine coexists safely alongside Apple's EFI loader, though a dedicated `4096 MiB` `/boot` avoids free-space pressure when storing multiple kernel snapshots.

</div>

## BTRFS Subvolumes

CachyOS Calamares creates the standard BTRFS subvolume layout automatically when formatting `/`:

```text
BTRFS root pool
├── @           -> /
├── @home       -> /home
├── @cache      -> /var/cache
├── @log        -> /var/log
└── @snapshots  -> /.snapshots
```

## Automatic BTRFS Mount Options (`03-optimise.sh`)

During `bash install.sh` (`03-optimise.sh --yes`), Iceunit backs up `/etc/fstab` to `/etc/fstab.bak` and automatically ensures your BTRFS mounts carry NVMe-optimised flags:

```text
UUID=<uuid>  /  btrfs  noatime,compress=zstd:1,space_cache=v2,discard=async,subvol=@  0 0
```

- `noatime`: eliminates access-time metadata writes on Apple NVMe
- `compress=zstd:1`: fast transparent compression with low CPU overhead
- `space_cache=v2`: modern free-space tree caching
- `discard=async`: non-blocking asynchronous NVMe TRIM

## ZRAM Swap

CachyOS configures compressed-RAM swap automatically via `zram-generator` (no swap partition required):

```text
/dev/zram0   15.4G   zstd compression
```

Verify after boot:

```bash
zramctl
swapon --show
```

<p class="verified-on"><span class="verified-icon" aria-hidden="true">✓</span> Verified on <time datetime="2026-12-29">29 December 2026</time> · MacBook Air 2020 · CachyOS 6.19.x-cachyos</p>
