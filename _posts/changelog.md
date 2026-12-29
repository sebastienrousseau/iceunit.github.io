---
title: "Changelog | CachyOS on MacBook Air 2020"
description: "Release history for Iceunit CachyOS MacBook Air 2020 scripts and Niri + Dux Shell configuration, from initial release through v0.0.3."
keywords: "Changelog, iceunit.com, CachyOS, Niri, Dux Shell, MacBook Air 2020"
date: "2026-12-29"
layout: "page"
language: "en-GB"
locale: "en_GB"
url: "https://iceunit.com/changelog/"
permalink: "https://iceunit.com/changelog/"
schema: "page"
schema_type: "Article"
changefreq: "monthly"
headline: "Changelog"
item_pub_date: "Tue, 29 Dec 2026 08:00:00 +0000"
last_build_date: "Tue, 29 Dec 2026 08:00:00 +0000"
robots: "index, follow"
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
nav_1_cur: ""
nav_2_cur: ""
nav_3_cur: ""
nav_4_cur: " aria-current=\"true\""
nav_5_cur: ""
---
## v0.0.3 - December 2026

### Added

- **Zero-Prerequisite Unified Installer (`install.sh`, `installer/`)**: auto-elevates via `sudo`, bootstraps `go` and `make` on fresh headless CachyOS TTY installs, runs `01-thermal-setup.sh` second to protect the CPU, adds `--minimal`, `--version`, `--manpage`, and `--completions`, and executes `99-verify-install.sh` automatically upon completion.
- **Niri + Dux Shell (`dux-shell`) Wayland Workstation (`05-desktop-base.sh`, `10-niri-setup.sh`)**: replaces GNOME and GDM with single-batch installation of `niri`, `dux-shell` (`dms`), `xwayland-satellite`, Wayland portals, `greetd` + `greetd-tuigreet` (`pam_gnome_keyring.so` unlock), Retina `2560x1600` `1.6x` output scaling, Force Touch trackpad tuning, Wayland HiDPI `environment.d` defaults, and Ghostty Retina configuration.
- **Full-Lifecycle Self-Healing Wi-Fi (`02-wifi-firmware.sh`)**: adds `macos-cache`, `live-iso` (with GPT ESP UUID auto-detection), unattended firmware recovery (`backup -> Apple EFI -> SHA-256 verified arch-mact2 package`), `brcmfmac` `feature_disable=0x82000`, and NetworkManager's `iwd` backend.
- **Power, Storage & Input Polish (`03-optimise.sh`)**: enables `tlp-pd` D-Bus power profiles alongside `tlp`, automatically backs up and tunes BTRFS `/etc/fstab` (`noatime,compress=zstd:1,space_cache=v2,discard=async`) in `--yes` mode, and configures `hid_apple` `fnmode=1`.
- **Standards & Release Provenance**: adds `GNUmakefile` FHS install contract, `iceunit(1)` manpage and bash/zsh/fish completions, `pkg/` distro recipes (AUR, Homebrew, deb, rpm, Nix), Go fuzz corpus replay, `KEYS.asc`, OpenSSF Scorecard, CycloneDX SBOMs, Sigstore keyless signing, and GitHub SLSA build provenance.

### Changed

- **Dual `apple_bce` / `t2bce` T2 Kernel Bridge**: Go installer preflight, `macbook-suspend-fix.service`, `08-maintenance.sh`, and `99-verify-install.sh` now detect both monolithic `apple_bce` and modular `t2bce` CachyOS kernel modules.
- **Kernel Parameters (`03-optimise.sh`, `04-bootloader.sh`)**: adds `intel_iommu=on iommu=pt` and removes lingering `pcie_aspm=off` from bootloader defaults.
- **Thermal Conflict Guard (`01-thermal-setup.sh`)**: disables conflicting `t2fanrd.service` when enabling `mbpfan`.
- **Security Dependencies**: upgrades `golang.org/x/sys` to `0.44.0` (`GO-2026-5024`, Go `1.25.0`) and `vite` to `^6.4.6` (`GHSA-p4f5-76q4-ffq7`).

### Fixed

- Resolves all 7 ShellCheck `0.12.0` `SC2337` `pipefail` + `grep -q` races, fixes fresh-install `--yes` handling for optional LUKS2 vaults, and resolves `SUDO_USER` `/root` home-directory bugs across `00-ai-dev-workstation.sh`, `40-dotfiles-link.sh`, and `50-mise-plugins.sh`.

---

## v0.0.2 - April 2026

### Performance

- Batch `pacman -Qq` queries into a single fork with associative-array lookups (`00-system-init.sh`, `03-optimise.sh`, `99-verify-install.sh`)
- Add 24-hour TTL cache for mirror ranking - skip re-ranking when mirrorlist is fresh (`00-system-init.sh`, `08-maintenance.sh`)
- Replace unbounded `strings.Builder` with fixed-capacity ring buffer (100 lines) in Go installer
- Replace sequential `io.MultiReader` with concurrent stdout/stderr goroutines in Go installer
- Resolve `projectRoot` once at startup instead of per-task in Go installer

### Fixed

- `vm.swappiness` `10` -> `133` - correct value for ZRAM (compressed-RAM swap benefits from aggressive swapping)
- `vm.dirty_writeback_centisecs` / `vm.dirty_expire_centisecs` `6000` -> `1500` - better responsiveness without excessive NVMe wear
- Removed `autodefrag` from BTRFS mount recommendations - causes write amplification on NVMe with no seek benefit
- Removed `pcie_aspm=off` from kernel cmdline - blanket disable reduces battery life by 10-15%
- Set TLP `PCIE_ASPM_ON_BAT=powersupersave` - per-device ASPM management by TLP replaces global kernel disable
- Fixed `tests/Dockerfile.unit` - missing `COPY tests/helpers/` and `COPY tests/contracts/` directives

### Docs

- Updated all documentation to reflect changed sysctl values, kernel parameters, BTRFS options, and TLP config
- Updated test count from 230 to 303

---

## v1.1.0 - March 2026

### Added

- `--dry-run` and `--help` flags across all scripts
- 230 unit tests using `bats-core` with full mock framework (`tests/*.bats`)
- Docker-based unit and integration test containers on Arch Linux
- Consolidated CI workflow (`.github/workflows/tests.yml`)

### Fixed

- `02-wifi-firmware.sh`: replaced glob patterns in backup/restore with `find` commands for fish shell compatibility
- `03-optimise.sh`: replaced `sudo -u "$SUDO_USER"` with direct `HOME` override to avoid hanging AUR helpers
- `05-mount-vault.sh`: added `$USER` fallback via `whoami` for container environments
- `tests/integration/run-all.sh`: fixed `((PASS++))` arithmetic under `set -e`

---

## v1.0.0 - March 2026

Initial public release. All scripts field-tested on MacBook Air 2020 (`MacBookAir9,1`) running CachyOS kernel `6.19.x`.
