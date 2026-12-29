<!-- SPDX-License-Identifier: Apache-2.0 OR MIT -->

# iceunit.com

The website for [iceunit](https://github.com/sebastienrousseau/iceunit),
the field-tested scripts and configuration for installing and optimising
CachyOS on the 2020 Intel MacBook Air (MacBookAir9,1) with the Apple T2
chip.

## Build

The site is built with [ssg](https://github.com/sebastienrousseau/static-site-generator),
pinned in `mise.toml`:

```sh
mise install
make build   # builds public/ and runs every check
make serve   # builds, then serves public/ on http://127.0.0.1:8000
```

| Path | Contents |
| --- | --- |
| `_posts/` | The pages, in Markdown with front matter |
| `_layouts/` | The anonymous Manual theme (`themes/manual` in ssg-themes.github.io, checked in CI) |
| `brand/` | The brand keys every page carries (`site.yml`) and each section's sidebar (`section-<dir>.yml`); `make brand` copies them into `_posts/` |
| `scripts/` | Brand-key sync, contrast gate, post-build fixes and checks, IndexNow |
| `static/` | `_redirects` for retired URLs |
| `worker/`, `wrangler.jsonc` | Cloudflare Workers static assets config |
| `docs/WEBSITE-RUNBOOK.md` | The site's runbook (WEBSITE-STANDARD part 2) |

Images are served only from cloudcdn.pro.

## Deploy

`.github/workflows/deploy-cloudflare.yml` deploys `iceunit-site-preview` on
workers.dev from `feat/**` pushes and `iceunit-site` on `iceunit.com/*` from
`main` once the `ICEUNIT_APEX_CUTOVER` repository variable is `true`.

## License

Dual-licensed under either of [Apache License, Version 2.0](LICENSE-APACHE)
or [MIT](LICENSE-MIT), at your option. Third-party licences are in
[`LICENSES/`](LICENSES/).
