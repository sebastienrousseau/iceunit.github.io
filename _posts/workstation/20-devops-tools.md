---
title: "DevOps Tools | CachyOS on MacBook Air 2020"
description: "20-devops-tools.sh installs essential DevOps tooling on CachyOS, including Kubernetes (kubectl, helm, k9s, stern, dive) and Terraform."
keywords: "DevOps Tools, CachyOS, MacBook Air 2020, T2"
author: "Sebastien Rousseau"
date: "2026-12-08"
layout: "workstation"
language: "en-GB"
hreflang: "en"
locale: "en_GB"
url: "https://iceunit.com/workstation/20-devops-tools/"
permalink: "https://iceunit.com/workstation/20-devops-tools/"
name: "CachyOS on MacBook Air 2020"
short_name: "iceunit"
schema: "page"
schema_type: "WebPage"
changefreq: "monthly"
headline: "DevOps Tools"
item_pub_date: "Tue, 08 Dec 2026 08:00:00 +0000"
last_build_date: "Tue, 08 Dec 2026 08:00:00 +0000"
robots: "index, follow"
eyebrow: "Workstation"
section: "Workstation"
section_href: "/workstation/overview/"
prev_href: "/workstation/10-gnome-productivity/"
prev_label: "10 · GNOME Speed"
next_href: "/workstation/30-security-tools/"
next_label: "30 · Security Tools"
---
**Status: Optional**

The `20-devops-tools.sh` script installs a modern DevOps toolchain, ensuring your MacBook Air is ready for cloud-native engineering.

## Tools Installed

- **Kubernetes**: `kubectl`, `helm`, `k9s`, `stern`, and `dive`.
- **Infrastructure**: `terraform` and `ansible`.
- **Utilities**: `rsync` for efficient file synchronisation.

## Features

- **Auto-completion**: Automatically generates and installs bash completion for `kubectl`.
- **System-wide**: Installs tools via `pacman` for easy updates.

## Running

```bash
sudo bash workstation/20-devops-tools.sh
```

<div class="callout callout-tip" role="note">

**Source**

View the full source on [GitHub](https://github.com/sebastienrousseau/iceunit/blob/main/workstation/20-devops-tools.sh).

</div>

<p class="verified-on"><span class="verified-icon" aria-hidden="true">✓</span> Verified on <time datetime="2026-04-01">1 April 2026</time> · MacBook Air 2020 · CachyOS 6.19.x-cachyos</p>
