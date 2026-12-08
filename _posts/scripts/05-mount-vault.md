---
title: "05-mount-vault.sh | CachyOS on MacBook Air 2020"
description: "05-mount-vault.sh unlocks the LUKS2 encrypted code vault with cryptsetup and mounts it from ~/.vault.img to ~/Code on CachyOS."
keywords: "05-mount-vault.sh, CachyOS, MacBook Air 2020, T2"
author: "Sebastien Rousseau"
date: "2026-12-08"
layout: "scripts"
language: "en-GB"
hreflang: "en"
locale: "en_GB"
url: "https://iceunit.com/scripts/05-mount-vault/"
permalink: "https://iceunit.com/scripts/05-mount-vault/"
name: "CachyOS on MacBook Air 2020"
short_name: "iceunit"
schema: "page"
schema_type: "SoftwareSourceCode"
changefreq: "monthly"
headline: "05-mount-vault.sh"
item_pub_date: "Tue, 08 Dec 2026 08:00:00 +0000"
last_build_date: "Tue, 08 Dec 2026 08:00:00 +0000"
robots: "index, follow"
eyebrow: "Core Scripts"
section: "Scripts"
section_href: "/scripts/overview/"
prev_href: "/scripts/04-bootloader/"
prev_label: "04 · Bootloader"
next_href: "/scripts/06-unmount-vault/"
next_label: "06 · Unmount Vault"
---
**Status: Optional**

Unlocks and mounts the LUKS2 encrypted code vault.
 Opens `~/.vault.img` via `cryptsetup` and mounts it at `~/Code`.

## Usage

```bash
bash scripts/05-mount-vault.sh [--dry-run] [--help]
```

You will be prompted for your LUKS passphrase via `sudo cryptsetup open`.

| Flag | Description |
|---|---|
| `--dry-run` | Preview all actions without modifying the system |
| `--help` | Show usage information and exit |

## What It Does

1. **Check if already mounted** — if `~/Code` is already a mount point (detected via `findmnt`), exits cleanly with a success message
2. **Verify vault image** — confirms `~/.vault.img` exists; errors if not found
3. **Open LUKS container** — runs `cryptsetup open` if `/dev/mapper/code_vault` does not already exist
4. **Mount** — mounts the decrypted device at `~/Code`
5. **Set ownership** — runs `chown` on the mount point (not recursive)

## Idempotent Behaviour

The script is safe to run multiple times. If the vault is already mounted, it exits immediately without error. If the LUKS container is already open but not mounted, it skips the `cryptsetup open` step and proceeds to mount.

## Files Modified

| Path | Purpose |
|---|---|
| `~/Code` | Mount point (created if missing) |
| `/dev/mapper/code_vault` | LUKS device mapper entry (opened) |

## Prerequisites

- `~/.vault.img` must exist (created by `00-setup-vault.sh`)
- `cryptsetup` installed
- `sudo` access for `cryptsetup open`, `mount`, and `chown`

<div class="callout callout-tip" role="note">

**Source**

View the full source on [GitHub](https://github.com/sebastienrousseau/iceunit/blob/main/scripts/05-mount-vault.sh).

</div>

<p class="verified-on"><span class="verified-icon" aria-hidden="true">✓</span> Verified on <time datetime="2026-04-01">1 April 2026</time> · MacBook Air 2020 · CachyOS 6.19.x-cachyos</p>
