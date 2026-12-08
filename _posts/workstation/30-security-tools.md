---
title: "Security Tools | CachyOS on MacBook Air 2020"
description: "30-security-tools.sh installs security tooling on CachyOS, including SOPS, Age and Gitleaks, and configures the UFW firewall."
keywords: "Security Tools, CachyOS, MacBook Air 2020, T2"
author: "Sebastien Rousseau"
date: "2026-12-08"
layout: "workstation"
language: "en-GB"
hreflang: "en"
locale: "en_GB"
url: "https://iceunit.com/workstation/30-security-tools/"
permalink: "https://iceunit.com/workstation/30-security-tools/"
name: "CachyOS on MacBook Air 2020"
short_name: "iceunit"
schema: "page"
schema_type: "WebPage"
changefreq: "monthly"
headline: "Security Tools"
item_pub_date: "Tue, 08 Dec 2026 08:00:00 +0000"
last_build_date: "Tue, 08 Dec 2026 08:00:00 +0000"
robots: "index, follow"
eyebrow: "Workstation"
section: "Workstation"
section_href: "/workstation/overview/"
prev_href: "/workstation/20-devops-tools/"
prev_label: "20 · DevOps Tools"
next_href: "/workstation/40-dotfiles-link/"
next_label: "40 · Dotfiles Link"
---
**Status: Optional**

The `30-security-tools.sh` script hardens the system and installs essential security utilities for secrets management and code auditing.

## Security Features

- **Firewall**: Enables and configures `UFW` with a "deny incoming, allow outgoing" default policy.
- **Secrets**: Installs `sops` and `age` for modern encrypted secrets management.
- **Auditing**: Provisions `gitleaks` to prevent accidental secret commits.
- **Communication**: Ensures `openssh` and `gnupg` are correctly configured.

## Running

```bash
sudo bash workstation/30-security-tools.sh
```

<div class="callout callout-tip" role="note">

**Source**

View the full source on [GitHub](https://github.com/sebastienrousseau/iceunit/blob/main/workstation/30-security-tools.sh).

</div>

<p class="verified-on"><span class="verified-icon" aria-hidden="true">✓</span> Verified on <time datetime="2026-04-01">1 April 2026</time> · MacBook Air 2020 · CachyOS 6.19.x-cachyos</p>
