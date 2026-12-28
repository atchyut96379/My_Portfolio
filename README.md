# Andrapalli Atchyutarao — Data Engineering Portfolio

Portfolio for data engineering, Azure and Google Cloud pipelines, and workflow orchestration.

Live production site: **https://atchyut96379.github.io/My_Portfolio/**

V3 is on `feature/portfolio-v3`. Keep it local until approved. Pushing to main triggers GitHub Pages.

Open index.html directly or run `python scripts/build_dist.py --preview` for an isolated build. Run `python tests/check_portfolio.py PATH_TO_BUILD` against the printed directory. With Playwright for Node and Chrome installed, run `node tests/v3.cjs PATH_TO_BUILD` for offline browser checks.

The quality test runs with Python 3. The daily reconciliation example requires Dagster. The SQL example targets BigQuery and uses inline sample data. The file selector simulates ADF branching locally.

## Contact

- Email: atchyut2025@gmail.com
- LinkedIn: https://www.linkedin.com/in/atchyutaraoa
- GitHub: https://github.com/atchyut96379
- Location: India

## Local preview

```powershell
python tests/serve_portfolio.py
```

Open http://127.0.0.1:8081/My_Portfolio/

## Tests

```powershell
python tests/check_portfolio.py
python tests/playwright_portfolio.py
```

## Public build

```powershell
python scripts/build_dist.py
```
