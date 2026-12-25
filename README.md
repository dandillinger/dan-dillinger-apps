# dan-dillinger-apps

Source for `apps.dandillinger.com`: a directory of Dan's personal apps, a page per app, a privacy policy and terms. Google's OAuth consent screens point here (projects US-262 to US-266, US-263).

- `apps.json`: one row per app; `listed: false` keeps an app off the directory while its page stays served.
- `tags.json`: the fixed tag list, each with the definition shown on app pages and `/tag/<slug>/`.
- `content/`: the text, as Markdown (wording approved by Dan before it is laid out).

- `assets/`: the stylesheet (design B tokens, copied from `dan-dillinger-site/docs/design/DESIGN.md`) and the background photo.
- `site/`: the built pages, committed. The host serves this folder as is; there is no build on the host.

**Adding an app:** one row in `apps.json`, one `content/apps/<slug>.md` (same sections as `phaseplan.md`), then `python3 scripts/build.py`, which writes the directory entry, the app page and the tag pages, and fails on a listed app with no page or a broken link. Commit `site/` with it. Text changes to a page Google reviews need Dan's OK first.

**Preview:** `python3 -m http.server 8765 --directory site`, and browse to `http://127.0.0.1:8765/`.

## Hosting runbook

Set up 2026-12-25 (projects US-266). You only need this again if hosting breaks or DNS moves.

| Piece | Where | Setting |
|-------|-------|---------|
| Site | Cloudflare Workers static assets, Worker `dan-dillinger-apps`, connected to this repo's `main` | `wrangler.jsonc`: serves `site/`, no build command; deploy command `npx wrangler deploy` |
| Deploys | Every push to `main` | A failed deploy leaves the previous version up |
| Custom domain | Worker → Domains → Custom Domains | `apps.dandillinger.com` (Cloudflare adds the DNS record; the zone is on Cloudflare) |
| Other addresses | `wrangler.jsonc` | `workers_dev` and `preview_urls` off, so `apps.dandillinger.com` is the only address |
| HTTPS | Cloudflare edge certificate | `http://` redirects by the zone's **Always Use HTTPS** |

**Redo from scratch:** Compute → Workers & Pages → Create application → Continue with GitHub → this repo; project name `dan-dillinger-apps` (must match `wrangler.jsonc`), build command blank, deploy command `npx wrangler deploy`; then Domains → Add Domain → `apps.dandillinger.com`.

Google's OAuth consent screens hold `https://apps.dandillinger.com/`, `/privacy/` and `/terms/`: those URLs never change.
