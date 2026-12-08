---
title: "06-unmount-vault.sh | CachyOS on MacBook Air 2020"
description: "06-unmount-vault.sh unmounts ~/Code and locks the LUKS2 encrypted code vault, closing the cryptsetup container on CachyOS."
keywords: "06-unmount-vault.sh, CachyOS, MacBook Air 2020, T2"
author: "Sebastien Rousseau"
date: "2026-12-08"
layout: "scripts"
language: "en-GB"
hreflang: "en"
locale: "en_GB"
url: "https://iceunit.com/scripts/06-unmount-vault/"
permalink: "https://iceunit.com/scripts/06-unmount-vault/"
name: "CachyOS on MacBook Air 2020"
short_name: "iceunit"
schema: "page"
schema_type: "SoftwareSourceCode"
changefreq: "monthly"
headline: "06-unmount-vault.sh"
item_pub_date: "Tue, 08 Dec 2026 08:00:00 +0000"
last_build_date: "Tue, 08 Dec 2026 08:00:00 +0000"
robots: "index, follow"
eyebrow: "Core Scripts"
section: "Scripts"
section_href: "/scripts/overview/"
prev_href: "/scripts/05-mount-vault/"
prev_label: "05 · Mount Vault"
next_href: "/scripts/07-install-apps/"
next_label: "07 · Install Apps"
---
**Status: Optional**

Unmounts and locks the LUKS2 encrypted code vault.
 Unmounts `~/Code` and closes the `cryptsetup` container.

## Usage

```bash
bash scripts/06-unmount-vault.sh [--dry-run] [--help]
```

| Flag | Description |
|---|---|
| `--dry-run` | Preview all actions without modifying the system |
| `--help` | Show usage information and exit |

## What It Does

1. **Unmount** — if `~/Code` is a mount point (detected via `findmnt`), unmounts it
2. **Close LUKS container** — if `/dev/mapper/code_vault` exists, closes it via `cryptsetup close`

## Busy Device Handling

If `umount` fails (typically because a terminal or process has its working directory inside `~/Code`), the script exits with an error message. To resolve:

1. Close any terminals or applications using files inside `~/Code`
2. Run `lsof +D ~/Code` to identify remaining processes
3. Re-run the script

## Idempotent Behaviour

Safe to run multiple times. If the vault is not mounted, the unmount step is skipped. If the LUKS container is already closed, the script reports success.

## Files Modified

| Path | Purpose |
|---|---|
| `~/Code` | Unmounted |
| `/dev/mapper/code_vault` | LUKS device mapper entry (closed) |

## Prerequisites

- `cryptsetup` installed
- `sudo` access for `umount` and `cryptsetup close`

<div class="callout callout-tip" role="note">

**Source**

View the full source on [GitHub](https://github.com/sebastienrousseau/iceunit/blob/main/scripts/06-unmount-vault.sh).

</div>

<p class="verified-on"><span class="verified-icon" aria-hidden="true">✓</span> Verified on <time datetime="2026-04-01">1 April 2026</time> · MacBook Air 2020 · CachyOS 6.19.x-cachyos</p>
