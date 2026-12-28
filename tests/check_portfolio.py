from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
html = (ROOT / "index.html").read_text(encoding="utf-8")
css = (ROOT / "css" / "styles.css").read_text(encoding="utf-8")
js = (ROOT / "js" / "main.js").read_text(encoding="utf-8")

required = [
    "Andrapalli Atchyutarao | Azure Data Engineer | ADF, Databricks, PySpark &amp; SQL",
    "Azure Data Engineer specializing in Azure Data Factory, ADLS Gen2, Databricks, PySpark, SQL, Delta Lake, ETL/ELT pipelines, data quality, and production delivery.",
    "Azure Data Engineer | Python | SQL | PySpark | Azure Data Factory | Databricks | Data Pipelines",
    "Building reliable Azure data platforms, ETL/ELT pipelines, and production-ready analytics solutions.",
    "Open to Career Opportunities",
    "Download Resume",
    "View Experience",
    "Explore Projects",
    "Contact Me",
    "Open to Azure Data Engineer and Forward Deployed Engineer opportunities focused on cloud data platforms, pipelines, and production delivery.",
    "Andrapalli_Atchyutarao_Data_Engineer.pdf",
    "Cognizant Technology Solutions India Pvt. Ltd.",
    "IKEA IT – People Platform ESG",
    "Azure Data Factory",
    "retail-order-fulfillment-lakehouse",
    "atchyut2025@gmail.com",
    "+91 9959469644",
    "India",
]

forbidden = [
    "Germany",
    "EU Blue Card",
    "visa sponsorship",
    "employer-sponsored",
    "work authorization",
    "relocation",
    "European job market",
    "Vedhansh",
    "Aangan",
    "Puja Store",
    "AIOps Platform",
    "AI Chatbot Backend",
    "Independent products",
    "Multi-tenant SaaS",
]

errors = []

for item in required:
    if item not in html:
        errors.append(f"Missing required content: {item}")

lowered = html.lower()
for item in forbidden:
    if item.lower() in lowered:
        errors.append(f"Forbidden or off-focus content found: {item}")

resume = ROOT / "assets" / "Andrapalli_Atchyutarao_Data_Engineer.pdf"
if not resume.exists() or resume.stat().st_size < 1000:
    errors.append("Resume PDF is missing or too small")

for path in [
    ROOT / "css" / "styles.css",
    ROOT / "js" / "main.js",
    ROOT / "robots.txt",
    ROOT / "sitemap.xml",
]:
    if not path.exists():
        errors.append(f"Missing file: {path.relative_to(ROOT)}")

if 'data-theme="dark"' not in css and "[data-theme=\"dark\"]" not in css:
    errors.append("Dark theme styles are missing")

if "portfolio-theme" not in js:
    errors.append("Theme persistence script is missing")

if errors:
    print("Portfolio checks failed:")
    for error in errors:
        print(f"- {error}")
    sys.exit(1)

print("Portfolio checks passed.")
