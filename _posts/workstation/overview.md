---
title: "Workstation Overview | CachyOS on MacBook Air 2020"
description: "Overview of the workstation provisioning scripts for CachyOS on the MacBook Air 2020: AI development, DevOps, security, dotfiles and mise."
keywords: "Workstation Overview, CachyOS, MacBook Air 2020, T2"
author: "Sebastien Rousseau"
date: "2026-12-08"
layout: "workstation"
language: "en-GB"
hreflang: "en"
locale: "en_GB"
url: "https://iceunit.com/workstation/overview/"
permalink: "https://iceunit.com/workstation/overview/"
name: "CachyOS on MacBook Air 2020"
short_name: "iceunit"
schema: "page"
schema_type: "WebPage"
changefreq: "monthly"
headline: "Workstation Overview"
item_pub_date: "Tue, 08 Dec 2026 08:00:00 +0000"
last_build_date: "Tue, 08 Dec 2026 08:00:00 +0000"
robots: "index, follow"
eyebrow: "Workstation"
section: "Workstation"
section_href: "/workstation/overview/"
prev_href: "/scripts/99-verify-install/"
prev_label: "99 · Verify Install"
next_href: "/workstation/05-desktop-base/"
next_label: "05 · Desktop Base"
---
In addition to the core hardware scripts, the repository includes a suite of workstation provisioning scripts located in the `workstation/` directory.

## Available Modules

| Script | Purpose | Status | Run As | Docs |
|---|---|---|---|---|
| [`05-desktop-base.sh`](/workstation/05-desktop-base/) | Desktop Foundation | Recommended | `sudo` | [Reference](/workstation/05-desktop-base/) |
| [`00-ai-dev-workstation.sh`](/workstation/00-ai-dev-workstation/) | AI/LLM & Dev Stack | Optional | `sudo` | [Reference](/workstation/00-ai-dev-workstation/) |
| [`10-gnome-productivity.sh`](/workstation/10-gnome-productivity/) | GNOME Speed & UI Tweaks | Optional | User | [Reference](/workstation/10-gnome-productivity/) |
| [`20-devops-tools.sh`](/workstation/20-devops-tools/) | K8s & Terraform Stack | Optional | `sudo` | [Reference](/workstation/20-devops-tools/) |
| [`30-security-tools.sh`](/workstation/30-security-tools/) | Firewall & Secrets | Optional | `sudo` | [Reference](/workstation/30-security-tools/) |
| [`40-dotfiles-link.sh`](/workstation/40-dotfiles-link/) | Symbolic Config Links | Optional | User | [Reference](/workstation/40-dotfiles-link/) |
| [`50-mise-plugins.sh`](/workstation/50-mise-plugins/) | Mise Plugin Infrastructure | Optional | User | [Reference](/workstation/50-mise-plugins/) |

## Integration

Workstation scripts run independently via their Makefile targets (e.g., `make ai-dev`, `make mise-plugins`). The interactive Iceunit installer (`make install`) handles core hardware scripts only. Run workstation modules individually or in sequence as needed.

## Design Principles

- **Developer First**: Tools are chosen for modern, high-performance engineering workflows.
- **System-Aware**: Scripts detect existing configurations and skip redundant steps.
- **Idempotent**: Safe to run multiple times without side effects.
