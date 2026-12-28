from pathlib import Path
import sys

from playwright.sync_api import sync_playwright

sys.path.insert(0, str(Path(__file__).resolve().parent))
from paths import PROJECT_ROOT, SITE_ROOT

SHOTS = PROJECT_ROOT / "review" / "screenshots"
SHOTS.mkdir(parents=True, exist_ok=True)
BASE = "http://127.0.0.1:8081/My_Portfolio"


def capture(page, name, full_page=False):
    page.screenshot(path=str(SHOTS / name), full_page=full_page)


def reveal_page(page):
    page.evaluate(
        """async () => {
          const delay = (ms) => new Promise((resolve) => setTimeout(resolve, ms));
          const height = document.body.scrollHeight;
          for (let y = 0; y < height; y += 600) {
            window.scrollTo(0, y);
            await delay(40);
          }
          window.scrollTo({ top: 0, behavior: "instant" });
          document.querySelectorAll('.reveal').forEach((el) => el.classList.add('visible'));
        }"""
    )


def set_theme(page, theme):
    page.evaluate(f"localStorage.setItem('portfolio-theme', '{theme}')")
    page.reload(wait_until="networkidle")
    reveal_page(page)


def main():
    failures = []
    with sync_playwright() as p:
        browser = p.chromium.launch()
        context = browser.new_context(viewport={"width": 1440, "height": 900})
        context.grant_permissions(["clipboard-read", "clipboard-write"])
        page = context.new_page()
        console_errors = []
        failed_requests = []
        page.on("pageerror", lambda exc: console_errors.append(str(exc)))
        page.on("requestfailed", lambda req: failed_requests.append(req.url))
        page.goto(BASE + "/", wait_until="networkidle")

        content = page.content()
        for stale in [
            "Independent product engineering",
            "Vedhansh",
            "id=\"products\"",
            "id=\"ai\"",
            "ATS-friendly resume download",
            "Architecture proposal",
            "Microsoft Fabric",
        ]:
            if stale in content:
                failures.append(f"Stale content still present: {stale}")

        if page.locator("h1").count() != 1:
            failures.append("Homepage should contain one h1")

        page.locator(".more summary").click()
        page.locator(".more-menu a[href='#education']").click()
        page.wait_for_timeout(300)
        edu_top = page.locator("#education-title").bounding_box()
        if not edu_top or edu_top["y"] < 70:
            failures.append("Education heading is hidden under the sticky header")

        page.locator("#nav-links a[href='#certifications']").click()
        page.wait_for_timeout(300)
        cert_top = page.locator("#cert-title").bounding_box()
        if not cert_top or cert_top["y"] < 70:
            failures.append("Certifications heading is hidden under the sticky header")

        page.locator("#contact").scroll_into_view_if_needed()
        page.get_by_role("button", name="Copy Email").click()
        page.wait_for_timeout(200)
        status = page.locator("#copy-status").inner_text()
        if "Email copied" not in status and "Please copy:" not in status:
            failures.append("Copy email status missing")

        theme_before = page.locator("html").get_attribute("data-theme")
        page.locator("#theme-toggle").click()
        theme_after = page.locator("html").get_attribute("data-theme")
        if theme_before == theme_after:
            failures.append("Theme did not change")
        page.reload(wait_until="networkidle")
        if page.locator("html").get_attribute("data-theme") != theme_after:
            failures.append("Theme preference was not persisted")

        resume = page.request.get(f"{BASE}/assets/resume/Andrapalli_Atchyutarao_Data_Engineer.pdf")
        if resume.status != 200:
            failures.append(f"Resume download failed: {resume.status}")
        if b"%PDF" not in resume.body()[:8]:
            failures.append("Resume response is not a PDF")

        source = page.request.get(f"{BASE}/data-analysis-demo/analyze.py")
        if source.status != 200 or b"def analyze" not in source.body():
            failures.append("Sales analysis source file is not available")

        chart = page.request.get(f"{BASE}/data-analysis-demo/output/summary_chart.png")
        if chart.status != 200 or chart.body()[:8] != b"\x89PNG\r\n\x1a\n":
            failures.append("Sales analysis chart is missing or invalid")

        page.locator("#lakehouse-details").scroll_into_view_if_needed()
        page.locator(".gallery-open").first.click()
        if not page.locator("#lightbox").evaluate("el => el.open"):
            failures.append("Gallery lightbox did not open")
        first_src = page.locator("#lightbox-image").get_attribute("src")
        page.locator("#lightbox-next").click()
        second_src = page.locator("#lightbox-image").get_attribute("src")
        if first_src == second_src:
            failures.append("Gallery next control did not change the image")
        page.keyboard.press("ArrowLeft")
        page.keyboard.press("Escape")
        if page.locator("#lightbox").evaluate("el => el.open"):
            failures.append("Gallery lightbox did not close with Escape")

        if page.locator(".arch-desktop").count() == 0 or page.locator("text=Databricks Bronze").count() == 0:
            failures.append("Sequential lakehouse architecture diagram is missing")

        for width, height, label in [
            (360, 800, "w360"),
            (390, 844, "mobile"),
            (430, 932, "w430"),
            (768, 1024, "tablet"),
            (1024, 768, "w1024"),
            (1366, 768, "w1366"),
            (1440, 900, "desktop"),
            (1920, 1080, "w1920"),
        ]:
            page.set_viewport_size({"width": width, "height": height})
            for theme in ("light", "dark"):
                page.goto(BASE + "/", wait_until="networkidle")
                set_theme(page, theme)
                overflow = page.evaluate(
                    "document.documentElement.scrollWidth > document.documentElement.clientWidth + 1"
                )
                if overflow:
                    failures.append(f"Horizontal overflow at {width}px {theme}")
                if width in (390, 768, 1440):
                    capture(page, f"{label}-{theme}.png")
                    capture(page, f"{label}-{theme}-full.png", full_page=True)

        page.set_viewport_size({"width": 1440, "height": 900})
        page.goto(BASE + "/", wait_until="networkidle")
        set_theme(page, "light")
        capture(page, "desktop-light-full.png", full_page=True)
        capture(page, "01_Hero_Light.png")
        for section_id, name in [
            ("about", "03_About.png"),
            ("experience", "04_Experience.png"),
            ("skills", "05_Technical_Skills.png"),
            ("projects", "06_Featured_Projects.png"),
            ("lakehouse-details", "07_Lakehouse_Case_Study.png"),
            ("certifications", "15_Certifications.png"),
            ("education", "16_Education.png"),
            ("contact", "17_Contact.png"),
        ]:
            page.locator(f"#{section_id}").scroll_into_view_if_needed()
            page.wait_for_timeout(150)
            capture(page, name)
        page.locator(".diagram").first.scroll_into_view_if_needed()
        capture(page, "08_Architecture_Diagram.png")
        page.locator(".gallery figure").nth(0).scroll_into_view_if_needed()
        capture(page, "09_Revenue_Report.png")
        page.locator(".gallery figure").nth(1).scroll_into_view_if_needed()
        capture(page, "10_Fulfillment_Report.png")
        page.locator(".gallery figure").nth(2).scroll_into_view_if_needed()
        capture(page, "11_Reliability_Report.png")
        page.locator(".gallery-open").first.click()
        capture(page, "12_Image_Gallery.png")
        page.keyboard.press("Escape")
        page.locator("#food-delivery").scroll_into_view_if_needed()
        capture(page, "13_Food_Delivery_Pipeline.png")
        page.locator("#sales-analysis").scroll_into_view_if_needed()
        capture(page, "14_Sales_Analysis.png")

        set_theme(page, "dark")
        page.locator("#home").scroll_into_view_if_needed()
        capture(page, "desktop-dark-full.png", full_page=True)
        capture(page, "02_Hero_Dark.png")

        page.set_viewport_size({"width": 768, "height": 1024})
        set_theme(page, "light")
        capture(page, "tablet-light-full.png", full_page=True)
        set_theme(page, "dark")
        capture(page, "tablet-dark-full.png", full_page=True)

        page.set_viewport_size({"width": 390, "height": 844})
        page.goto(BASE + "/", wait_until="networkidle")
        set_theme(page, "light")
        capture(page, "mobile-light-full.png", full_page=True)
        page.get_by_role("button", name="Open menu").click()
        if page.locator("#menu-btn").get_attribute("aria-expanded") != "true":
            failures.append("Mobile menu did not open")
        capture(page, "18_Mobile_Navigation.png")
        page.keyboard.press("Escape")
        if page.locator("#menu-btn").get_attribute("aria-expanded") != "false":
            failures.append("Mobile menu did not close with Escape")
        page.get_by_role("button", name="Open menu").click()
        page.locator("#nav-links a[href='#experience']").click()
        if page.locator("#menu-btn").get_attribute("aria-expanded") != "false":
            failures.append("Mobile menu did not close after navigation")
        page.locator(".arch-mobile").scroll_into_view_if_needed()
        capture(page, "mobile-architecture.png")
        set_theme(page, "dark")
        capture(page, "mobile-dark-full.png", full_page=True)

        for missing_path in [
            "/does-not-exist.html",
            "/missing-page",
            "/projects/missing-page",
            "/projects/example/missing-page",
        ]:
            missing = page.request.get(BASE + missing_path)
            if missing.status != 404:
                failures.append(f"Missing page {missing_path} status was {missing.status}")
            body = missing.text()
            if "/My_Portfolio/" not in body or ("/My_Portfolio/css/styles.css" not in body and "<style>" not in body):
                failures.append(f"404 stylesheet path missing for {missing_path}")

        page.goto(BASE + "/missing-page", wait_until="networkidle")
        if page.locator("h1").inner_text() != "Page not found":
            failures.append("Custom 404 page did not render")
        capture(page, "19_Custom_404.png")
        page.get_by_role("link", name="Return to Portfolio").click()
        page.wait_for_url(BASE + "/")

        og = page.request.get(f"{BASE}/assets/og-image.png")
        if og.status != 200:
            failures.append("Open Graph image is missing")
        else:
            page.goto(BASE + "/assets/og-image.png")
            capture(page, "20_Social_Preview.png")

        if console_errors:
            failures.append("Console errors: " + "; ".join(console_errors))
        local_failures = [url for url in failed_requests if "127.0.0.1" in url]
        if local_failures:
            failures.append("Failed local requests: " + "; ".join(local_failures))

        browser.close()

    report = PROJECT_ROOT / "review" / "playwright-results.txt"
    report.parent.mkdir(parents=True, exist_ok=True)
    if failures:
        report.write_text("Playwright checks failed:\n" + "\n".join(f"- {item}" for item in failures), encoding="utf-8")
        print("Playwright checks failed:")
        for item in failures:
            print(f"- {item}")
        raise SystemExit(1)
    report.write_text(f"Playwright checks passed for {SITE_ROOT}.\n", encoding="utf-8")
    print("Playwright checks passed.")


if __name__ == "__main__":
    main()
