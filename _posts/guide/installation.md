---
title: "Running the Installer | CachyOS on MacBook Air 2020"
description: "Step-by-step CachyOS installation on the MacBook Air 2020 using Calamares with dual-boot macOS partition guidance."
keywords: "Running the Installer, CachyOS, MacBook Air 2020, T2"
author: "Sebastien Rousseau"
date: "2026-12-08"
layout: "guide"
language: "en-GB"
hreflang: "en"
locale: "en_GB"
url: "https://iceunit.com/guide/installation/"
permalink: "https://iceunit.com/guide/installation/"
name: "CachyOS on MacBook Air 2020"
short_name: "iceunit"
schema: "page"
schema_type: "TechArticle"
changefreq: "monthly"
headline: "Running the Installer"
item_pub_date: "Tue, 08 Dec 2026 08:00:00 +0000"
last_build_date: "Tue, 08 Dec 2026 08:00:00 +0000"
robots: "index, follow"
eyebrow: "Installation"
section: "Guide"
section_href: "/guide/introduction/"
prev_href: "/guide/partition-layout/"
prev_label: "Partition Layout"
next_href: "/guide/bootloader/"
next_label: "Bootloader: Limine"
---
## CachyOS Hello / Calamares

Boot from the USB, open the **CachyOS Hello** app, and click **Install System**. This launches the Calamares graphical installer.

Work through the steps:

1. **Location** — timezone and locale
2. **Keyboard** — layout (the MacBook keyboard is detected automatically via `apple_bce`)
3. **Partitions** — see below
4. **Users** — create your user account; keep the username lowercase with no spaces
5. **Summary** — review and click **Install**

## Partitions Screen

Choose **Manual partitioning** if you want dual-boot with macOS. Select your existing EFI partition (`nvme0n1p1`) and set:
- Mount point: `/boot`
- **Do not format** — this preserves macOS boot files

Create or select the remaining space for the root partition with BTRFS.

<div class="callout callout-warning" role="note">

**Do not format the EFI partition**

The EFI partition contains macOS bootloader files. Formatting it will prevent macOS from booting. Set the mount point only, not the format flag.

</div>

## Kernel Selection

During the CachyOS install, select the **linux-cachyos** kernel (BORE scheduler). This is the kernel all scripts and this guide are tested against.

## First Boot

After install, the system boots into Limine. See [Bootloader](/guide/bootloader/) for configuration and snapshot recovery. Select **CachyOS** from the boot menu.

<div class="callout callout-danger" role="note">

**Run thermal setup immediately**

Without intervention, the CPU can sustain 100°C at near-idle fan speeds. See [Thermal Setup](/guide/thermal-setup/) — this is the most important post-install step.

</div>

The first thing to do after logging in:

```bash
# Update the system
sudo pacman -Syu

# Install prerequisites
sudo pacman -S --needed go make git

# Clone the scripts repo
git clone https://github.com/sebastienrousseau/iceunit.git
cd iceunit

# Run the interactive Iceunit (ICU) installer for automated setup
sudo make install

# Finally, verify your system health
make verify
```

<p class="verified-on"><span class="verified-icon" aria-hidden="true">✓</span> Verified on <time datetime="2026-04-01">1 April 2026</time> · MacBook Air 2020 · CachyOS 6.19.x-cachyos</p>
