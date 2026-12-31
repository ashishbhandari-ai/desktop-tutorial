# The interactive site — “2,300 a day”

A single-file data-story website built from this repository's research:
the 8 reproducible charts, the 78-statistic register, findings F1–F10,
recommendations R1–R8, and the honest audit (16 corrections, 19 limitations).

**Files:** `index.html` (everything) + `assets/charts/fig1–fig8.png`
(copied from `../03_Data_and_Statistics/Charts/` — regenerate there with
`python3 make_charts.py`, then re-copy).

## Run it locally (what the preview does)

```bash
python3 -m http.server 8000 --bind 0.0.0.0   # from big-website/
# open http://localhost:8000
```

Links to `../05_Research_Paper/…`, `../06_Analysis/…` etc. resolve when the
*repository root* is served, e.g. `python3 -m http.server 8000` from the repo
root and open `/big-website/`. On GitHub Pages serving the repo root, both work.

## Publish it — pick one

**GitHub Pages (free, recommended):**
1. Push/merge to the default branch.
2. Repo → Settings → Pages → Source: **Deploy from a branch**, Branch: `main`, Folder: `/big-website` *(or `/ (root)` after copying `index.html` + `assets/` to root)*.
3. Your site is live at `https://<user>.github.io/<repo>/big-website/` — use that URL in `../11_Launch_Pack/02_Launch_Posts.md`.

**WordPress:** use `../11_Launch_Pack/01_WordPress_Article.md` instead — it's the same story as a publishable article; link back to this site for the charts/calculator.

**Any static host** (Netlify, Vercel, Cloudflare Pages): point it at the
`big-website/` folder; no build step.

## What's interactive

- Live “permits since you opened this page” counter at the 2024/25 peak rate
- Gross wage-gap calculator (Nepal vs Malaysia/Qatar minimum wages from the register)
- Animated counters/bars, reading-progress bar, chart lightbox (click any chart)
- Recommendation filter by horizon (Now / Next / Long run)
- Print stylesheet for a clean paper copy

## Honesty rules built into the page

Education/quintile gradients are badged **Grade C · pending table check**;
the causal question is presented as *withdrawn*, not answered; no primary
data is claimed. Keep those badges if you edit the copy — they are the point.
