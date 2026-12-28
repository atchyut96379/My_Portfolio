from pathlib import Path
import shutil
import sys
import tempfile

PROJECT_ROOT = Path(__file__).resolve().parents[1]
DIST = PROJECT_ROOT / "dist"

ALLOW_FILES = [
    "index.html",
    "404.html",
    "favicon.svg",
    "favicon.ico",
    "robots.txt",
    "sitemap.xml",
    ".nojekyll",
]
ALLOW_DIRS = [
    "css",
    "js",
    "assets/resume",
    "assets/fonts",
    "data-analysis-demo",
]
ALLOW_ASSET_FILES = [
    "assets/og-image.png",
    "assets/pipeline.svg",
]


def copy_file(relative: str) -> None:
    source = PROJECT_ROOT / relative
    if not source.is_file():
        raise FileNotFoundError(f"Missing public file: {relative}")
    target = DIST / relative
    target.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(source, target)


def copy_dir(relative: str) -> None:
    source = PROJECT_ROOT / relative
    if not source.is_dir():
        raise FileNotFoundError(f"Missing public directory: {relative}")
    target = DIST / relative
    if target.exists():
        shutil.rmtree(target)
    shutil.copytree(
        source,
        target,
        ignore=shutil.ignore_patterns("__pycache__", "*.pyc", ".DS_Store", "*.ttf"),
    )


def inline_css(html_name: str, css_href: str) -> None:
    html_path = DIST / html_name
    css = (DIST / "css" / "styles.css").read_text(encoding="utf-8")
    css = css.replace("../assets/fonts/", "assets/fonts/" if html_name == "index.html" else "/My_Portfolio/assets/fonts/")
    html = html_path.read_text(encoding="utf-8")
    html = html.replace(f'<link rel="preload" href="{css_href}" as="style">\n  ', "")
    html = html.replace(
        f'<link rel="stylesheet" href="{css_href}">',
        f"<style>\n{css}\n</style>",
    )
    html_path.write_text(html, encoding="utf-8")


def main() -> None:
    global DIST
    if "--preview" in sys.argv:
        (PROJECT_ROOT / "review" / "screenshots").mkdir(parents=True, exist_ok=True)
        DIST = Path(tempfile.mkdtemp(prefix="portfolio-v3-", dir=PROJECT_ROOT / "review" / "screenshots")) / "site"
    if DIST.exists():
        shutil.rmtree(DIST)
    DIST.mkdir(parents=True)
    for relative in ALLOW_FILES + ALLOW_ASSET_FILES:
        copy_file(relative)
    for relative in ALLOW_DIRS:
        copy_dir(relative)
    inline_css("index.html", "css/styles.css")
    inline_css("404.html", "/My_Portfolio/css/styles.css")
    print(f"Built public site at {DIST}")


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print(f"Build failed: {exc}")
        sys.exit(1)
