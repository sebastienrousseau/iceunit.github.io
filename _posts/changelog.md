---
title: "Changelog | CachyOS on MacBook Air 2020"
description: "Release history and known issues for the CachyOS MacBook Air 2020 scripts and configuration, from v1.0.0 to the v0.0.2 performance release."
keywords: "Changelog, iceunit.com, CachyOS, MacBook Air 2020"
date: "2026-12-08"
layout: "page"
language: "en-GB"
locale: "en_GB"
url: "https://iceunit.com/changelog/"
permalink: "https://iceunit.com/changelog/"
schema: "page"
schema_type: "Article"
changefreq: "monthly"
headline: "Changelog"
item_pub_date: "Tue, 08 Dec 2026 08:00:00 +0000"
last_build_date: "Tue, 08 Dec 2026 08:00:00 +0000"
robots: "index, follow"
name: "CachyOS on MacBook Air 2020"
short_name: "iceunit"
author: "Sebastien Rousseau"
hreflang: "en"
brand_label: "CachyOS · MacBook Air 2020"
site_description: "Complete guide to installing and optimising CachyOS on the 2020 Intel MacBook Air (MacBookAir9,1) with T2 chip support."
logo: "https://cloudcdn.pro/iceunit/v1/logos/iceunit.svg"
favicon: "https://cloudcdn.pro/iceunit/v1/favicons/favicon.svg"
icon_apple: "https://cloudcdn.pro/iceunit/v1/logos/iceunit.png"
img_origin: "https://cloudcdn.pro"
og_image: "https://cloudcdn.pro/iceunit/v1/images/og-image.png"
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
nav_1_cur: ""
nav_2_cur: ""
nav_3_cur: ""
nav_4_cur: " aria-current=\"true\""
nav_5_cur: ""
---
## v0.0.2 — April 2026

### Performance

- Batch `pacman -Qq` queries into a single fork with associative-array lookups (`00-system-init.sh`, `03-optimise.sh`, `99-verify-install.sh`)
- Add 24-hour TTL cache for mirror ranking — skip re-ranking when mirrorlist is fresh (`00-system-init.sh`, `08-maintenance.sh`)
- Replace unbounded `strings.Builder` with fixed-capacity ring buffer (100 lines) in Go installer
- Replace sequential `io.MultiReader` with concurrent stdout/stderr goroutines in Go installer
- Resolve `projectRoot` once at startup instead of per-task in Go installer

### Fixed

- `vm.swappiness` `10` → `133` — correct value for ZRAM (compressed-RAM swap benefits from aggressive swapping)
- `vm.dirty_writeback_centisecs` / `vm.dirty_expire_centisecs` `6000` → `1500` — better responsiveness without excessive NVMe wear
- Removed `autodefrag` from BTRFS mount recommendations — causes write amplification on NVMe with no seek benefit
- Removed `pcie_aspm=off` from kernel cmdline — blanket disable kills 10-15% battery life
- Set TLP `PCIE_ASPM_ON_BAT=powersupersave` — per-device ASPM management by TLP replaces global kernel disable
- Fixed `tests/Dockerfile.unit` — missing `COPY tests/helpers/` and `COPY tests/contracts/` directives

### Docs

- Updated all documentation to reflect changed sysctl values, kernel parameters, BTRFS options, and TLP config
- Updated test count from 230 to 303

---

## v1.1.0 — March 2026

### Added
- `--dry-run` flag on all scripts — preview actions without modifying the system
- `--help` flag on all scripts — display usage information
- 230 unit tests using bats-core with full mock framework (`tests/*.bats`)
- Docker-based unit test container (`tests/Dockerfile.unit`) on Arch Linux
- Docker-based integration test container (`tests/Dockerfile.integration`) on Arch Linux with real packages
- Consolidated CI workflow (`.github/workflows/tests.yml`) with ShellCheck, unit tests, and integration tests
- Unit tests for all 6 workstation scripts (`tests/w*.bats`)
- Expanded integration tests covering workstation dry-run and additional core scripts
- Testing section in README, CONTRIBUTING, and scripts overview docs

### Fixed
- `02-wifi-firmware.sh`: replaced glob patterns in backup/restore with `find` commands for fish shell compatibility
- `03-optimise.sh`: replaced `sudo -u "$SUDO_USER"` with direct `HOME` override to avoid hanging AUR helpers
- `05-mount-vault.sh`: added `$USER` fallback via `whoami` for environments where `$USER` is unset (e.g. Docker containers)
- `tests/integration/run-all.sh`: fixed `((PASS++))` arithmetic causing `set -e` to exit when counter is zero

---

## v1.0.0 — March 2026

Initial public release. All scripts field-tested on MacBook Air 2020 (MacBookAir9,1) running CachyOS kernel 6.19.x.

### Added
- `00-setup-vault.sh` — first-time LUKS2 encrypted vault setup with interactive size selection
- `01-thermal-setup.sh` — mbpfan installation and fan curve configuration for APP0001:00 ACPI path
- `02-wifi-firmware.sh` — BCM4377b firmware verify, backup, restore, and re-install
- `03-optimise.sh` — Ice Lake kernel params, TLP drop-in, PipeWire T2 audio config, suspend fix service
- `04-bootloader.sh` — Limine management, optional rEFInd install, EFI boot order management
- `05-mount-vault.sh` — unlock and mount LUKS2 code vault
- `06-unmount-vault.sh` — lock and unmount LUKS2 code vault
- VitePress documentation site

### Fixed
- Replaced all glob patterns (`applesmc.*`) with `find` commands for fish shell compatibility
- Removed `sudo -u` AUR helper calls (paru/yay hang when called via sudo -u inside sudo session)
- Fan sysfs path now detected dynamically via ACPI path instead of hardcoded `applesmc.768`
- mbpfan config uses `coretemp` sensors only (applesmc TC* sensors not available via expected path on 6.19.x)

### Known Issues
- Webcam support varies by kernel version — check T2 Linux roadmap
- Thunderbolt-specific features limited
