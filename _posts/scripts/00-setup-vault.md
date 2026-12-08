---
title: "00-setup-vault.sh | CachyOS on MacBook Air 2020"
description: "00-setup-vault.sh creates a LUKS2-encrypted BTRFS loopback container for source code on CachyOS MacBook Air 2020."
keywords: "00-setup-vault.sh, CachyOS, MacBook Air 2020, T2"
author: "Sebastien Rousseau"
date: "2026-12-08"
layout: "scripts"
language: "en-GB"
hreflang: "en"
locale: "en_GB"
url: "https://iceunit.com/scripts/00-setup-vault/"
permalink: "https://iceunit.com/scripts/00-setup-vault/"
name: "CachyOS on MacBook Air 2020"
short_name: "iceunit"
schema: "page"
schema_type: "SoftwareSourceCode"
changefreq: "monthly"
headline: "00-setup-vault.sh"
item_pub_date: "Tue, 08 Dec 2026 08:00:00 +0000"
last_build_date: "Tue, 08 Dec 2026 08:00:00 +0000"
robots: "index, follow"
eyebrow: "Core Scripts"
section: "Scripts"
section_href: "/scripts/overview/"
prev_href: "/scripts/00-system-init/"
prev_label: "00 · System Init"
next_href: "/scripts/01-thermal-setup/"
next_label: "01 · Thermal Setup"
---
**Status: Optional**

First-time creation of a LUKS2-encrypted BTRFS loopback container for securing source code and secrets.
 The vault lives at `~/.vault.img` and mounts at `~/Code`. Run this script **once** on a fresh install.

## Usage

```bash
bash scripts/00-setup-vault.sh [--dry-run] [--help]
```

The script is interactive — it prompts for vault size and LUKS passphrase.

| Flag | Description |
|---|---|
| `--dry-run` | Preview all actions without modifying the system |
| `--help` | Show usage information and exit |

## What It Does

1. **Preflight checks** — verifies `cryptsetup` and `btrfs-progs` are installed, confirms no existing vault image or mount
2. **Size selection** — displays available disk space and prompts for vault size (default: 60 GB)
3. **Image creation** — allocates a fixed-size file via `fallocate` (falls back to `dd`)
4. **LUKS2 encryption** — formats the image with `aes-xts-plain64`, 512-bit key, SHA-512 hash, Argon2id KDF
5. **BTRFS formatting** — creates a BTRFS filesystem labelled `CODE_REPOS` inside the encrypted container
6. **Mount and own** — mounts at `~/Code` and sets ownership to the current user
7. **Verification** — confirms the mount succeeded and displays LUKS container details
8. **LUKS Header Backup** — backs up the LUKS2 header to `~/.vault.img.header.bak` for disaster recovery

## LUKS2 Parameters

| Parameter | Value |
|---|---|
| Type | LUKS2 |
| Cipher | `aes-xts-plain64` |
| Key size | 512 bits |
| Hash | SHA-512 |
| KDF | Argon2id |

## Files Modified

| Path | Purpose |
|---|---|
| `~/.vault.img` | Encrypted container image (created) |
| `~/Code` | Mount point directory (created) |
| `~/.vault.img.header.bak` | LUKS2 header backup (created) |

## Prerequisites

- `cryptsetup` — `sudo pacman -S cryptsetup`
- `btrfs-progs` — `sudo pacman -S btrfs-progs`
- Sufficient disk space for the chosen vault size

## Input Validation

- Size must match `[1-9][0-9]*[GgMm]` — values like `0G` are rejected
- Mount detection uses `findmnt` instead of parsing `mount` output

<div class="callout callout-tip" role="note">

**Source**

View the full source on [GitHub](https://github.com/sebastienrousseau/iceunit/blob/main/scripts/00-setup-vault.sh).

</div>

<p class="verified-on"><span class="verified-icon" aria-hidden="true">✓</span> Verified on <time datetime="2026-04-01">1 April 2026</time> · MacBook Air 2020 · CachyOS 6.19.x-cachyos</p>
