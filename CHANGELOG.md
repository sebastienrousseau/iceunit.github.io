# Changelog

All notable changes to iceunit.com are documented here. The format is
based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

## [0.0.2]

### Added

- The iceunit.com site, ported from the VitePress site the library
  repository published with GitHub Pages: the same 38 pages at the same
  paths (now with a trailing slash), built with ssg 0.0.77 on the iceunit
  theme, derived from the Lucid documentation theme. `/troubleshooting`
  and `/feed.xml` redirect (301) to `/guide/troubleshooting/` and
  `/rss.xml`.
- Hosting on Cloudflare Workers static assets: `iceunit-preview` on
  workers.dev for feature branches and `iceunit` on `iceunit.com/*` from
  `main`, held back until `ICEUNIT_APEX_CUTOVER` is `true` so the apex
  keeps serving the GitHub Pages site until the owner's cutover.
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
