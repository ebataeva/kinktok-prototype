# KinkTok — clickable prototype

A Streamlit prototype of the KinkTok BDSM education and community platform.
It demonstrates the product decisions from `PROJECT.md` as a working flow rather
than a document:

- **Age assurance gate** — simulated 18+ attestation, no identity document held
- **Teaching is the front door** — the feed stays locked until the four required
  curriculum tracks are complete
- **Vertical feed** — pillar filters, content warnings, reveal-on-demand posts
- **Verified educators** — badge scope and the vetting pipeline
- **Trust & safety** — age assurance, moderation layers, viewer controls, EU compliance

All content is placeholder seed data. There are no real accounts, no media
files, and nothing is collected, transmitted, or stored.

## Run locally

```bash
pip install -r requirements.txt
```

```bash
streamlit run streamlit_app.py
```

The app opens at http://localhost:8501.

## Layout

```
streamlit_app.py       entry point — age gate, shared state, navigation
content.py             seed data: tracks, lessons, creators, feed items
app_pages/
  home.py              vision, problem framing, v1 scope
  learn.py             curriculum with progress tracking
  feed.py              vertical feed, gated behind onboarding
  creators.py          verified educator profiles and vetting
  trust.py             age assurance, moderation, compliance
.streamlit/config.toml theme (light and dark)
requirements.txt       streamlit>=1.57
```

## Deploy to Streamlit Community Cloud

The entry point is `streamlit_app.py` and dependencies are in
`requirements.txt`, so the app is deploy-ready as-is.

1. Push this directory to a **public** GitHub repository. Community Cloud
   cannot read private repos on the free tier.
2. Sign in at https://share.streamlit.io with the GitHub account that owns the
   repo and authorise Streamlit.
3. Choose **Create app** → **Deploy a public app from GitHub**, then set:
   - Repository: `<owner>/<repo>`
   - Branch: `main`
   - Main file path: `streamlit_app.py` (or `site/streamlit_app.py` if the app
     is not at the repo root)
4. Deploy. The first build takes a couple of minutes.

No secrets are required — the app has no external dependencies or API calls, so
the **Secrets** section can be left empty.

### Note on content policy

Streamlit Community Cloud is a general-purpose host with its own terms of use.
This prototype contains only educational text about safety, consent, anatomy,
and communication — no explicit media. A production build carrying the fully
explicit content described in `PROJECT.md` would need a host whose terms permit
legal adult content, which Community Cloud is not intended for.
