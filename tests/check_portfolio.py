from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from paths import PROJECT_ROOT, SITE_ROOT

html = (SITE_ROOT / "index.html").read_text(encoding="utf-8")
css = (SITE_ROOT / "css" / "styles.css").read_text(encoding="utf-8")
js = (SITE_ROOT / "js" / "main.js").read_text(encoding="utf-8")
not_found = (SITE_ROOT / "404.html").read_text(encoding="utf-8")

required = [
    "Andrapalli Atchyutarao | Data Engineer | Azure, GCP &amp; Data Orchestration",
    "Cloud Data <br>",
    "Open to opportunities",
    "Download Resume",
    "View Resume",
    "Explore projects",
    "8+ years of IT experience",
    "open to international roles",
    "assets/pipeline.svg",
    "VERITAS COMUNICATIONS PRIVATE LIMITED",
    "+91 9959469644",
    "SitusAMC",
    "IKEA IT",
    "T-Mobile",
    "Bloomberg SFTP",
    "Smart Spot Award",
    "Retail Order Fulfillment Lakehouse",
    "Daily food delivery ingestion",
    "Let's talk data engineering.",
    "assets/resume/Andrapalli_Atchyutarao_Data_Engineer.pdf",
    'id="lakehouse"',
    "View source",
    "Documentation",
    "Sample output",
    "CopyOrdersToParquet",
    "Only delivered orders with both timestamps",
    "Sample results",
    "Recovery test",
    "Databricks Auto Loader",
    "Current role",
]

forbidden = [
    "Germany",
    "EU Blue Card",
    "visa sponsorship",
    "ATS-friendly resume download",
    "dbt",
    "MyGate Society",
    "Gate Pass System",
    "Apartment Management",
    "Independent product engineering",
    "Vedhansh",
    "Aangan",
    "AI Chatbot",
    "id=\"products\"",
    "id=\"ai\"",
    "Verified employment history from the current resume",
    "Only skills supported by the resume",
    "Primary showcase",
    "Secondary section",
    "Listed validity",
    "Current status unverified",
    "React",
    "Next.js",
    "Architecture proposal",
    "does not include an implementation",
    "Microsoft Fabric",
    "executive-revenue.png",
    "fulfillment-operations.png",
    "data-reliability.png",
    "Original Power BI reports",
    "HTML view",
    "Portfolio visualization",
    "This illustration is not",
    "screenshot",
    "generated from",
]

errors = []
for name in ("executive-revenue.png", "fulfillment-operations.png", "data-reliability.png"):
    for image in (SITE_ROOT / "assets").rglob(name):
        errors.append(f"Removed Power BI image in public assets: {image}")

for item in required:
    if item not in html:
        errors.append(f"Missing required content: {item}")

lowered = html.lower()
for item in forbidden:
    if item.lower() in lowered:
        errors.append(f"Forbidden or removed content found: {item}")

if "Bronze" in html and "M260 232 H419" in html:
    errors.append("Lakehouse diagram still uses the old parallel Bronze/Silver/Gold layout")

if "/My_Portfolio/" not in not_found or "/My_Portfolio/favicon.svg" not in not_found:
    errors.append("404 page is missing GitHub Pages base paths")
if "/My_Portfolio/css/styles.css" not in not_found and "<style>" not in not_found:
    errors.append("404 page is missing stylesheet delivery")

for path in [
    SITE_ROOT / "assets" / "pipeline.svg",
    SITE_ROOT / "assets" / "resume" / "Andrapalli_Atchyutarao_Data_Engineer.pdf",
    SITE_ROOT / "assets" / "og-image.png",
    SITE_ROOT / "assets" / "fonts" / "Manrope.woff2",
    SITE_ROOT / "assets" / "fonts" / "JetBrainsMono-Medium.woff2",
    SITE_ROOT / "css" / "styles.css",
    SITE_ROOT / "js" / "main.js",
    SITE_ROOT / "robots.txt",
    SITE_ROOT / "sitemap.xml",
    SITE_ROOT / "favicon.svg",
    SITE_ROOT / "favicon.ico",
    SITE_ROOT / "data-analysis-demo" / "analyze.py",
    SITE_ROOT / "data-analysis-demo" / "output" / "summary_chart.png",
    SITE_ROOT / "data-analysis-demo" / "output" / "report.txt",
]:
    if not path.exists():
        errors.append(f"Missing file: {path}")

pdf = (SITE_ROOT / "assets" / "resume" / "Andrapalli_Atchyutarao_Data_Engineer.pdf").read_bytes()[:8]
if b"%PDF" not in pdf:
    errors.append("Resume file is not a PDF")

for image_path in [
    SITE_ROOT / "assets" / "og-image.png",
    SITE_ROOT / "data-analysis-demo" / "output" / "summary_chart.png",
]:
    data = image_path.read_bytes()
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        errors.append(f"Image is not a valid PNG: {image_path.name}")

if "#1d4ed8" not in css.lower() or "[data-theme=\"dark\"]" not in css:
    errors.append("Design tokens for light and dark themes are missing")
if "#070e1d" not in css.lower() or "#50e1ee" not in css.lower():
    errors.append("V3 theme tokens are missing")

if "portfolio-theme" not in js or "ORDERS_FILE_NOT_FOUND" not in js:
    errors.append("Theme persistence or file handling example is missing")

if errors:
    print("Portfolio checks failed:")
    for error in errors:
        print(f"- {error}")
    sys.exit(1)

print(f"Portfolio checks passed for {SITE_ROOT}.")
print(f"Project root: {PROJECT_ROOT}")
