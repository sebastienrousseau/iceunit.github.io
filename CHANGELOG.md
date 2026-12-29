# Changelog

All notable changes to iceunit.com are documented here. The format is
based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

## [Unreleased]

### Changed

- The Cloudflare Workers say what they are: `iceunit` is now `iceunit-site` and
  `iceunit-preview` is now `iceunit-site-preview`. The route and the site are
  unchanged.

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
