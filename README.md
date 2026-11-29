# dan-dillinger-apps

Source for `apps.dandillinger.com`: a directory of Dan's personal apps, a page per app, a privacy policy and terms. Google's OAuth consent screens point here (projects US-262 to US-266, US-263).

- `apps.json`: one row per app; `listed: false` keeps an app off the directory while its page stays served.
- `tags.json`: the fixed tag list, each with the definition shown on app pages and `/tag/<slug>/`.
- `content/`: the text, as Markdown (wording approved by Dan before it is laid out).

**Adding an app:** one row in `apps.json`, one `content/apps/<slug>.md`; the HTML is built by `scripts/build.py` (US-265).
