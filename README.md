# Mickyas Shawel: Marketing Data & Analytics Portfolio

Quarto website (Home, Digital Marketing, Marketing Analytics, Resume, RevealJS Case Study Deck, Traffic Analytics drop-down).

## Render
    quarto render          # writes the site to docs/
    python scripts/make_charts.py   # only after editing data/*.csv

## Publish (GitHub Pages)
1. Create repo `mjshawell/portfolio-site-IBM-6500` (if you use another name, change `site-url`, `repo-url` and `robots.txt`).
2. Push everything with git or GitHub Desktop (the web uploader drops folders).
3. Settings > Pages > Deploy from branch > `main` / `/docs`.

## To finish
- Add the new site's GA4 Measurement ID in `_quarto.yml` (`google-analytics:`), link Search Console.
- Verify resume facts and the certification list; add a LinkedIn link if you want one.
