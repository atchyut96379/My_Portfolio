from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
SHOTS = ROOT / "review" / "screenshots"
SHOTS.mkdir(parents=True, exist_ok=True)
BASE = "http://127.0.0.1:8081/My_Portfolio"


def reveal(page):
    page.evaluate("document.querySelectorAll('.reveal').forEach((el) => el.classList.add('visible'))")


def main():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(viewport={"width": 1440, "height": 900})
        page.goto(BASE + "/", wait_until="networkidle")
        page.evaluate("localStorage.setItem('portfolio-theme', 'light')")
        page.reload(wait_until="networkidle")
        reveal(page)
        page.evaluate("document.getElementById('projects').scrollIntoView({behavior:'instant', block:'start'})")
        page.wait_for_timeout(200)
        page.screenshot(path=str(SHOTS / "06_Featured_Projects.png"))
        page.locator(".arch-desktop").scroll_into_view_if_needed()
        page.wait_for_timeout(200)
        page.screenshot(path=str(SHOTS / "08_Architecture_Diagram.png"))
        page.locator("#certifications").scroll_into_view_if_needed()
        page.screenshot(path=str(SHOTS / "15_Certifications.png"))
        page.screenshot(path=str(SHOTS / "desktop-light-full.png"), full_page=True)
        browser.close()
    print("Recaptured affected screenshots.")


if __name__ == "__main__":
    main()
