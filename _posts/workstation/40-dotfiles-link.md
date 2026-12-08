---
title: "Dotfiles Link | CachyOS on MacBook Air 2020"
description: "40-dotfiles-link.sh manages symbolic links from your local ~/.dotfiles repository to the system configuration directories on CachyOS."
keywords: "Dotfiles Link, CachyOS, MacBook Air 2020, T2"
author: "Sebastien Rousseau"
date: "2026-12-08"
layout: "workstation"
language: "en-GB"
hreflang: "en"
locale: "en_GB"
url: "https://iceunit.com/workstation/40-dotfiles-link/"
permalink: "https://iceunit.com/workstation/40-dotfiles-link/"
name: "CachyOS on MacBook Air 2020"
short_name: "iceunit"
schema: "page"
schema_type: "WebPage"
changefreq: "monthly"
headline: "Dotfiles Link"
item_pub_date: "Tue, 08 Dec 2026 08:00:00 +0000"
last_build_date: "Tue, 08 Dec 2026 08:00:00 +0000"
robots: "index, follow"
eyebrow: "Workstation"
section: "Workstation"
section_href: "/workstation/overview/"
prev_href: "/workstation/30-security-tools/"
prev_label: "30 · Security Tools"
next_href: "/workstation/50-mise-plugins/"
next_label: "50 · Mise Plugins"
---
**Status: Optional**

The `40-dotfiles-link.sh` script automates the creation of symbolic links from your local dotfiles repository to the system configuration directories.

## How It Works

1. Checks that `~/.dotfiles` exists. If missing, the script exits with a warning.
2. Creates `~/.config` if it does not already exist.
3. Calls `link_file()` for each mapping listed below. `link_file` accepts a source path and a destination path.

## Current Mappings

| Source | Destination | Type |
|--------|-------------|------|
| `~/.dotfiles/config/nvim` | `~/.config/nvim` | Directory |
| `~/.dotfiles/config/starship.toml` | `~/.config/starship.toml` | File |

## Safety

The `link_file` helper never overwrites existing files or directories. Before creating a symlink it checks whether the destination already exists — if it does, the link is skipped and a timestamped log message records the decision. This means you can re-run the script at any time without risking data loss.

## Running

```bash
bash workstation/40-dotfiles-link.sh
```

## Adding Your Own

To link additional dotfiles, add a `link_file` call to the script:

```bash
link_file "$HOME/.dotfiles/config/tmux/tmux.conf" "$HOME/.config/tmux/tmux.conf"
```

The function handles directory creation, existence checks, and logging automatically.

<div class="callout callout-tip" role="note">

**Source**

View the full source on [GitHub](https://github.com/sebastienrousseau/iceunit/blob/main/workstation/40-dotfiles-link.sh).

</div>

<p class="verified-on"><span class="verified-icon" aria-hidden="true">✓</span> Verified on <time datetime="2026-04-01">1 April 2026</time> · MacBook Air 2020 · CachyOS 6.19.x-cachyos</p>
