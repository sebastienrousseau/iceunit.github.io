<!-- SPDX-License-Identifier: Apache-2.0 OR MIT -->

# CachyOS on MacBook Air 2020 Website Runbook

Domain: iceunit.com · Repository: sebastienrousseau/iceunit.github.io ·
Worker: iceunit-site
Last verified: 2026-12-29

Part 2 of `WEBSITE-STANDARD.md` with the placeholders filled:
{{SITE}} CachyOS on MacBook Air 2020 (iceunit.com), {{OUTPUT_DIR}}
`public`, {{CONTACT}}
<https://github.com/sebastienrousseau/iceunit/security/advisories/new>,
{{POLICY_URL}} <https://github.com/sebastienrousseau/iceunit/security/policy>,
{{RETIRED}} `/troubleshooting` to `/guide/troubleshooting/`,
`/workstation/10-gnome-productivity` to `/workstation/10-niri-setup/`, and
`/feed.xml` to `/rss.xml`. Until this site, iceunit.com was a VitePress
site published by GitHub Pages from the library repository
sebastienrousseau/iceunit; its pages move here unchanged, at the same
paths with a trailing slash.

## 1. Hosting and deploy

- [x] Workers named by product and type
  (2026-12-29: `iceunit` is now `iceunit-site` and `iceunit-preview` is now
  `iceunit-site-preview`; earlier entries use the old names.)
- [x] wrangler config: preview and env.production, route iceunit.com/*
  (2026-12-08: `wrangler.jsonc`, `iceunit-preview` with workers_dev,
  `env.production` `iceunit` with route `iceunit.com/*`, zone
  `iceunit.com`.)
- [x] not_found_handling 404-page; html_handling auto-trailing-slash
  (2026-12-08: `wrangler.jsonc`; under `wrangler dev` (4.168.0)
  `/no-such-page`, `/404` and `/404/` answered 404 with the site's
  404 page, `/guide/faq` 307 to `/guide/faq/`.)
- [x] Deploy workflow: preview on pull requests, production from main
  (2026-12-08: `deploy-cloudflare.yml`: dry run on pull requests, preview
  on `feat/**` pushes, production from `main` gated on the
  `ICEUNIT_APEX_CUTOVER` variable.)
- [ ] Deploy token created by the owner and stored as a secret.
  Pending: owner runs `/tmp/iceunit.github.io/finish-release.sh`, which
  sets `CLOUDFLARE_API_TOKEN` and `CLOUDFLARE_ACCOUNT_ID`.
- [x] GitHub Pages kept as fallback until one release has shipped.
  Not applicable: this repository never published to GitHub Pages; the
  previous apex origin is the library repository's Pages site, retired
  only after this site serves the apex from its Worker.

## 2. Cloudflare zone

- [ ] DNSSEC on, DS at registrar, AD returned. Pending: owner zone script
  (2026-12-08: `dig +dnssec iceunit.com @1.1.1.1` returned no `ad` flag).
- [ ] Apex and www proxied; verification records DNS-only. Pending: owner
  zone script (2026-12-08: apex and www resolve to Cloudflare proxy
  addresses 104.21.42.111 and 172.67.161.164).
- [x] SPF -all, DMARC reject, null MX, empty DKIM (2026-12-08: TXT
  `v=spf1 -all`; `_dmarc` `p=reject`; MX `0 .`; `*._domainkey`
  `v=DKIM1; p=`.)
- [x] CAA (2026-12-08: `dig CAA iceunit.com` lists letsencrypt.org,
  pki.goog, ssl.com, comodoca.com and digicert.com, the authorities
  Cloudflare uses.)
- [ ] Full (strict), TLS >= 1.2, TLS 1.3, Always HTTPS, HTTPS rewrites.
  Pending: owner zone script (2026-12-08: `http://iceunit.com/` answered
  301 to `https://iceunit.com/`).
- [ ] HSTS 12 months, includeSubDomains, preload; preload list submitted.
  Pending: owner zone script (2026-12-08: the apex sends
  `max-age=31536000; includeSubDomains; preload`; preload list not
  checked).
- [ ] Redirect 1: retired paths (`/troubleshooting`), ordered first.
  Pending: owner zone script. Until then the Worker's `_redirects`
  answers `/troubleshooting` and `/troubleshooting/` with 301 to
  `/guide/troubleshooting/` (checked under `wrangler dev`).
- [ ] Redirect 2: www to apex, one hop, both schemes. Pending: owner zone
  script (2026-12-08: `http://www.iceunit.com/guide/faq?q=1` answered
  301 to `https://www.iceunit.com/guide/faq?q=1`, not the apex).
- [ ] Redirect 3: /index.html to directory. Pending: owner zone script.
- [ ] Redirect 4: trailing slash. Pending: owner zone script.
- [ ] Security headers rule, CSP covering every third-party host (the
  pages use only cloudcdn.pro, for images). Pending: owner zone script.
- [ ] Cache rule for fingerprinted assets. Pending: owner zone script.
- [ ] WAF managed rules and the scanner/method block rule. Pending: owner
  zone script.
- [ ] Rate limit, log read after one week. Pending: owner zone script.
- [ ] Bot Fight Mode off, no AI-crawler block, Email Obfuscation off.
  Pending: owner zone script.
- [ ] security.txt: Contact, Policy, Expires. Pending: Cloudflare's
  managed security.txt answers `/.well-known/security.txt` on the apex
  today (Contact a personal mailbox, Policy on sebastienrousseau.com);
  the build publishes RFC 9116 files at `/.well-known/security.txt` and
  `/security.txt` (Contact the library's advisory form, Expires
  2027-12-31, Policy, Canonical, Preferred-Languages). The owner turns
  the managed file off, or aligns it, in the zone.

## 3. Build

- [x] ssg at the latest release, pinned in mise (2026-12-08: latest
  release v0.0.77 per the releases/latest redirect; `mise.toml`
  `"cargo:ssg" = "0.0.77"`; CI downloads the v0.0.77 musl archive and
  checks SHA-256
  4e2633b0eb55bdfeac9f585e1b1f32a8f5d4b12fcf6eaaa36593982db5a55452,
  re-computed from the release asset.)
- [x] Post-build script idempotent; drops unpublished outputs
  (2026-12-08: running `post-build.py` and `prune-output.py` a second
  time over a built `public/` left the tree's SHA-256 unchanged; nested
  sitemaps, the news sitemap, the CNAME, `humans.txt`, `.meta/`,
  `.ssg/`, `.ssg-cache/` and `.ssg-plugin-cache.json` are removed;
  ai-plugin.json and mcp.json are off in `ssg.toml`.)
- [x] No development host in the output (2026-12-08: `check-seo.py`
  reported 0 problems; `grep -rlE '127\.0\.0\.1|localhost' public`
  found none.)

## 4. Pages and SEO

- [x] Canonical, og:url, hreflang, sitemap and links use /x/ (2026-12-08:
  `check-seo.py`: 0 problems.)
- [x] Titles <= 60, descriptions 110 to 160, unique (2026-12-08: checked
  for all 38 indexable pages when they were ported; 18 descriptions
  outside the range were rewritten from facts on the same page.)
- [x] One h1 per page (2026-12-08: one `<h1` in each of the 39 built
  pages.)
- [x] noindex on 404, thank-you and retired pages; not in the sitemap
  (2026-12-08: `404.html` carries `noindex, follow`; the sitemap lists
  38 pages, not the 404; retired paths are redirects, not pages.)
- [x] JSON-LD valid (2026-12-08: `ssg audit` jsonld gate OK; every
  `ld+json` block parses; the FAQ page carries 10 Question entities.)
- [x] llms.txt (2026-12-08: written by `post-build.py` from the sitemap.)
- [ ] Every external link 200; forms post to real endpoints. Pending:
  the six cloudcdn.pro images under `iceunit/v1/` answer 404 until the
  owner uploads them. The other 35 external URLs answered 200
  (2026-12-08); moved ones (the renamed repository, t2linux, Claude
  Code, Factory, ssg) point at their current addresses. The site has no
  forms.
- [x] Image alt, width and height; social cards (2026-12-08: `ssg audit`
  images gate OK; og:image `iceunit/v1/images/og-image.png` 1200x630.)

## 5. Search consoles

- [ ] Google Search Console verified; sitemap submitted; old ones
  removed. Pending: owner, after the apex cutover (two Google
  verification TXT records exist).
- [ ] Bing Webmaster Tools verified; sitemap submitted. Pending: owner.
- [ ] Ahrefs Webmaster Tools verified; site audit run. Pending: owner.
- [ ] Fixed issues sent for validation after the release. Pending: owner.

## 6. Release

- [ ] feat/v0.0.2 pull request, preview checked, merged by the owner.
  Pending: `/tmp/iceunit.github.io/finish-release.sh` (the repository
  does not exist on GitHub yet).

## 7. Verification (live domain, after deploy)

- [ ] Every check in WEBSITE-STANDARD.md section 7 passes. Pending: the
  apex cutover.

## Log

- 2026-12-08: repository created locally; the 38 VitePress pages ported
  to ssg 0.0.77 on the anonymous Manual theme (from Lucid); `make build` passes
  (contrast 66 pairs, quality gate 10/10, `ssg audit` all gates passed,
  check-seo 0 problems); `wrangler dev` serves `/` 200, every sitemap
  URL 200, `/no-such-page` 404, `/troubleshooting` and `/feed.xml` 301.
  iceunit.com still serves the VitePress build from GitHub Pages
  (`x-github-request-id` present).
- 2026-12-29: synced v0.0.3 Niri + Dux Shell (`dux-shell`), minimal CachyOS
  installation guide, self-healing Broadcom `BCM4377b` Wi-Fi (`macos-cache`,
  `live-iso`, `0x82000`, `iwd`), dual `apple_bce`/`t2bce` bridge docs, and
  `tlp-pd` power profile guides from `sebastienrousseau/iceunit`; replaced
  `/workstation/10-gnome-productivity/` with `/workstation/10-niri-setup/`
  and added 301 redirect in `static/_redirects`.
