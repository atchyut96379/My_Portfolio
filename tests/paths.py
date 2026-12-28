from pathlib import Path
import os
import sys

PROJECT_ROOT = Path(__file__).resolve().parents[1]


def resolve_site_root() -> Path:
    explicit = os.environ.get("PORTFOLIO_SITE")
    if explicit:
        candidate = Path(explicit).expanduser().resolve()
        if (candidate / "index.html").is_file():
            return candidate
        raise FileNotFoundError(f"PORTFOLIO_SITE does not contain index.html: {candidate}")

    if len(sys.argv) > 1 and not sys.argv[1].startswith("-"):
        candidate = Path(sys.argv[1]).expanduser().resolve()
        if (candidate / "index.html").is_file():
            return candidate

    site_dir = PROJECT_ROOT / "site"
    if (site_dir / "index.html").is_file():
        return site_dir

    dist_dir = PROJECT_ROOT / "dist"
    if (dist_dir / "index.html").is_file() and os.environ.get("PORTFOLIO_USE_DIST") == "1":
        return dist_dir

    return PROJECT_ROOT


SITE_ROOT = resolve_site_root()
