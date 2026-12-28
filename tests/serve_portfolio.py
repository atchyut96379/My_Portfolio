from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import unquote, urlparse
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from paths import SITE_ROOT

PREFIX = "/My_Portfolio"
ALLOWED_PREFIXES = (
    "/index.html",
    "/404.html",
    "/favicon.svg",
    "/favicon.ico",
    "/robots.txt",
    "/sitemap.xml",
    "/css/",
    "/js/",
    "/assets/",
    "/data-analysis-demo/",
)


class Handler(SimpleHTTPRequestHandler):
    def translate_path(self, path):
        parsed = urlparse(path)
        clean = unquote(parsed.path)
        if clean == PREFIX:
            clean = PREFIX + "/"
        if clean.startswith(PREFIX + "/"):
            clean = clean[len(PREFIX):]
        elif clean == "/":
            clean = "/index.html"
        relative = clean.lstrip("/") or "index.html"
        if relative == "":
            relative = "index.html"
        public_path = "/" + relative
        allowed = public_path in {
            "/index.html",
            "/404.html",
            "/favicon.svg",
            "/favicon.ico",
            "/robots.txt",
            "/sitemap.xml",
        } or public_path.startswith(ALLOWED_PREFIXES[6:])
        if not allowed and public_path != "/":
            return str(SITE_ROOT / "__missing__")
        target = (SITE_ROOT / relative).resolve()
        if SITE_ROOT not in target.parents and target != SITE_ROOT:
            return str(SITE_ROOT / "__missing__")
        if target.is_dir():
            target = target / "index.html"
        return str(target)

    def send_custom_404(self):
        self.send_response(404)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.end_headers()
        self.wfile.write((SITE_ROOT / "404.html").read_bytes())

    def send_error(self, code, message=None, explain=None):
        if code == 404:
            self.send_custom_404()
            return
        super().send_error(code, message, explain)

    def do_GET(self):
        translated = Path(self.translate_path(self.path))
        if not translated.exists():
            self.send_custom_404()
            return
        super().do_GET()


if __name__ == "__main__":
    server = ThreadingHTTPServer(("127.0.0.1", 8081), Handler)
    print(f"Serving {SITE_ROOT} at http://127.0.0.1:8081/My_Portfolio/")
    server.serve_forever()
