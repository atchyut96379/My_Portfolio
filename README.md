# Andrapalli Atchyutarao — Azure Data Engineer Portfolio

Professional portfolio for Azure Data Engineer and Forward Deployed Engineer applications.

Live site: **https://atchyut96379.github.io/My_Portfolio/**

## Contact

- Email: atchyut2025@gmail.com
- Phone: +91 9959469644
- LinkedIn: https://www.linkedin.com/in/atchyutaraoa
- GitHub: https://github.com/atchyut96379
- Location: India

## Resume

Downloadable ATS-friendly resume:

- `assets/Andrapalli_Atchyutarao_Data_Engineer.pdf`

## Local preview

```powershell
python -m http.server 8080
```

Open http://localhost:8080

## Structure

| Path | Purpose |
|------|---------|
| `index.html` | Portfolio website |
| `css/styles.css` | Light and dark themes, layout, accessibility |
| `js/main.js` | Theme toggle, mobile navigation, email copy |
| `assets/` | Resume PDF |
| `data-analysis-demo/` | Python sales analysis project |
| `retail-sales-analytics-powerbi/` | Power BI retail analytics documentation |
| `tests/check_portfolio.py` | Content, SEO, and restriction checks |

## Content sources

Portfolio copy is taken from the current resume and public GitHub repositories. Experience, certifications, and project capabilities are not invented. Sparse repositories are described only from their published README or source files.

## Tests

```powershell
python tests/check_portfolio.py
```

## GitHub Pages

The repository deploys through `.github/workflows/deploy-pages.yml` on pushes to `main`.

If Pages is not enabled:

1. Open https://github.com/atchyut96379/My_Portfolio/settings/pages
2. Set **Source** to **GitHub Actions**
3. Re-run the deploy workflow if needed
