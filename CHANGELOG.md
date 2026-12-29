# Changelog

All notable changes to iceunit.com are documented here. The format is
based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

## [0.0.3] - 2026-12-29

### Added

- Minimal CachyOS headless installation workflow (`Limine`, `No Desktop`,
  `4096 MiB` `/boot`, `btrfs` `/`, and `bash install.sh` / `--minimal`) on
  `/guide/installation/` and `/guide/partition-layout/`.
- `/workstation/10-niri-setup/` reference page with a `DIAGRAM-STANDARD.md`
  Mermaid configuration graph, Retina `1.6x` output details, and `Command (⌘)`
  keybinding table.
- 301 redirect in `static/_redirects` from retired
  `/workstation/10-gnome-productivity/` to `/workstation/10-niri-setup/`.

### Changed

- Synced guide, scripts, workstation, home page, and `/changelog/` content with
  `sebastienrousseau/iceunit` `v0.0.3`: Niri + Dux Shell + `greetd-tuigreet`,
  dual `apple_bce` / `t2bce` kernel bridge support, self-healing Broadcom
  `BCM4377b` Wi-Fi (`macos-cache`, `live-iso`, `feature_disable=0x82000`, `iwd`),
  `tlp-pd` D-Bus power profiles, and `hid_apple` `fnmode=1`.
- Cloudflare Workers named by product and type (`iceunit-site` and
  `iceunit-site-preview`).

### Removed

- Retired `/workstation/10-gnome-productivity/` page (redirected via 301 to
  `/workstation/10-niri-setup/`).

## [0.0.2]

### Added

- The iceunit.com site, ported from the VitePress site the library
  repository published with GitHub Pages: the same 38 pages at the same
  paths (now with a trailing slash), built with ssg 0.0.77 on the
  anonymous Manual theme (`themes/manual` in ssg-themes.github.io, from
  the Lucid documentation theme). The brand (site name, logo, links,
  sidebars, images, copyright holder) lives in `brand/`, and
  `scripts/brand_keys.py` copies it into every page's front matter and
  marks the current sidebar link and section; `make build` fails when a
  page is stale. `/troubleshooting`
  and `/feed.xml` redirect (301) to `/guide/troubleshooting/` and
  `/rss.xml`.
- Hosting on Cloudflare Workers static assets: `iceunit-preview` on
  workers.dev for feature branches and `iceunit` on `iceunit.com/*` from
  `main`, held back until `ICEUNIT_APEX_CUTOVER` is `true` so the apex
  keeps serving the GitHub Pages site until the owner's cutover.
- JSON-LD `dateModified` on every page (the post-build step skipped it
  because the page's `itemprop="dateModified"` meta matched its test),
  and og:description and twitter:description set to the page's meta
  description instead of the sidebar's first words.
- Build checks: colour-token contrast, ssg's quality gate and audit,
  fragment and SRI checks, and canonical URL checks; CodeQL and
  Dependabot for the workflows' actions.

### Changed

- Every image (logo, favicon, social card, hero and banner) loads from
  cloudcdn.pro.
- The privacy page names Cloudflare as the host; links to the renamed
  repository, the t2linux wiki, Claude Code and Factory point at their
  current addresses.

## [0.0.1]

### Added

- The repository: README, licences and VERSION.
