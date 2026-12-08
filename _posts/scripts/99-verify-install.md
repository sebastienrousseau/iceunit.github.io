---
title: "System Health Audit | CachyOS on MacBook Air 2020"
description: "Comprehensive system health audit for Iceunit. Verifies packages, services, kernel parameters, firmware, and storage mounts."
keywords: "System Health Audit, CachyOS, MacBook Air 2020, T2"
author: "Sebastien Rousseau"
date: "2026-12-08"
layout: "scripts"
language: "en-GB"
hreflang: "en"
locale: "en_GB"
url: "https://iceunit.com/scripts/99-verify-install/"
permalink: "https://iceunit.com/scripts/99-verify-install/"
name: "CachyOS on MacBook Air 2020"
short_name: "iceunit"
schema: "page"
schema_type: "SoftwareSourceCode"
changefreq: "monthly"
headline: "System Health Audit"
item_pub_date: "Tue, 08 Dec 2026 08:00:00 +0000"
last_build_date: "Tue, 08 Dec 2026 08:00:00 +0000"
robots: "index, follow"
eyebrow: "Core Scripts"
section: "Scripts"
section_href: "/scripts/overview/"
prev_href: "/scripts/08-maintenance/"
prev_label: "08 · Maintenance"
next_href: "/workstation/overview/"
next_label: "Overview"
---
**Status: Recommended**

The `99-verify-install.sh` script validates the full system configuration of your MacBook Air 2020.

## Audit Categories

### 1. Package Verification
Scans the local `pacman` database to ensure every required dependency from the `00-system-init` phase is present and accounted for.

### 2. Service Health
Verifies the active status of critical background daemons:
- **Thermal Control**: Checks if `mbpfan` is actively managing your fans.
- **Power Management**: Confirms `TLP` is active and `power-profiles-daemon` is masked.
- **Security**: Ensures the `UFW` firewall is protecting your network.
- **Containers**: Validates that `Docker` or `Podman` is ready for dev work.

### 3. Hardware Optimisation
Inspects configuration files and the active kernel state:
- **T2 Compatibility**: Checks for `intel_idle.max_cstate=4` and other critical T2 parameters.
- **Sleep Mode**: Confirms `deep` sleep is the default.
- **GPU Offload**: Verifies i915 GUC/HUC firmware offloading is configured.
- **Clock Sync**: Confirms RTC is set to UTC to match macOS.
- **Performance**: Validates Ice Lake-specific `sysctl` tweaks.

### 4. Firmware & Storage
- **BCM4377b**: Ensures Wi-Fi and Bluetooth firmware files are in the correct directory.
- **Code Vault**: Checks for the existence of the LUKS2 image and confirms it is mounted at `~/Code`.

## Running

```bash
make verify                                   # Standard audit
bash scripts/99-verify-install.sh --auto-fix  # Auto-fix failed checks
```

| Flag | Description |
|---|---|
| `--auto-fix` | Automatically run the relevant fix scripts for any failed checks |
| `--help` | Show usage information and exit |

## Visual Indicators

| Icon | Meaning | Action |
|---|---|---|
| **`✓`** (Green) | Active & Healthy | None |
| **`>`** (Purple) | Pending Success | **Reboot required** to apply changes. |
| **`✗`** (Red) | Failed / Missing | Run `sudo make install` to fix. |

## Prerequisites

- Root access for `--auto-fix` mode (read-only audit runs without root).

<div class="callout callout-tip" role="note">

**Source**

View the full source on [GitHub](https://github.com/sebastienrousseau/iceunit/blob/main/scripts/99-verify-install.sh).

</div>

<p class="verified-on"><span class="verified-icon" aria-hidden="true">✓</span> Verified on <time datetime="2026-04-01">1 April 2026</time> · MacBook Air 2020 · CachyOS 6.19.x-cachyos</p>
