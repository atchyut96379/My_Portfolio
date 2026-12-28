from pathlib import Path
import shutil
import zipfile

PROJECT_ROOT = Path(__file__).resolve().parents[1]
PACKAGE_ROOT = PROJECT_ROOT / "package_v22_final"
ZIP_PATH = PROJECT_ROOT / "Portfolio_V2_2_Final_Deployment_Review.zip"


def copytree(src: Path, dst: Path) -> None:
    if dst.exists():
        shutil.rmtree(dst)
    shutil.copytree(src, dst, ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))


def main() -> None:
    if PACKAGE_ROOT.exists():
        shutil.rmtree(PACKAGE_ROOT)
    PACKAGE_ROOT.mkdir()
    copytree(PROJECT_ROOT / "dist", PACKAGE_ROOT / "site")
    copytree(PROJECT_ROOT / "tests", PACKAGE_ROOT / "tests")
    copytree(PROJECT_ROOT / "review", PACKAGE_ROOT / "review")
    deployment = PACKAGE_ROOT / "deployment"
    deployment.mkdir()
    shutil.copy2(PROJECT_ROOT / ".github" / "workflows" / "deploy-pages.yml", deployment / "deploy-pages.yml")
    shutil.copy2(PROJECT_ROOT / "scripts" / "build_dist.py", deployment / "build_dist.py")
    (deployment / "DEPLOYMENT_INSTRUCTIONS.md").write_text(
        (PROJECT_ROOT / "review" / "13_DEPLOYMENT_GUIDE.md").read_text(encoding="utf-8"),
        encoding="utf-8",
    )
    (PACKAGE_ROOT / "README.md").write_text(
        "# Portfolio V2.2 Final Deployment Review\n\n"
        "This package contains the public website, tests, review evidence and deployment files.\n\n"
        "Start the local preview from the extracted package root:\n\n"
        "```powershell\npython tests/serve_portfolio.py\n```\n\n"
        "Open http://127.0.0.1:8081/My_Portfolio/\n",
        encoding="utf-8",
    )
    (PACKAGE_ROOT / "SETUP.md").write_text(
        "# Setup\n\n"
        "1. Extract this ZIP into a new directory.\n"
        "2. Open a terminal in the extracted folder.\n"
        "3. Install test dependencies if needed:\n\n"
        "```powershell\npython -m pip install -r tests/requirements.txt\npython -m playwright install chromium\n```\n\n"
        "4. Start the site:\n\n"
        "```powershell\npython tests/serve_portfolio.py\n```\n\n"
        "5. Run validation:\n\n"
        "```powershell\npython tests/check_portfolio.py\npython tests/playwright_portfolio.py\n```\n",
        encoding="utf-8",
    )
    if ZIP_PATH.exists():
        ZIP_PATH.unlink()
    with zipfile.ZipFile(ZIP_PATH, "w", compression=zipfile.ZIP_DEFLATED) as archive:
        for path in PACKAGE_ROOT.rglob("*"):
            if path.is_file():
                archive.write(path, path.relative_to(PACKAGE_ROOT).as_posix())
    print(f"Wrote {ZIP_PATH}")


if __name__ == "__main__":
    main()
