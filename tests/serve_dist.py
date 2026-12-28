import os
from pathlib import Path

os.environ["PORTFOLIO_SITE"] = str(Path(__file__).resolve().parents[1] / "dist")

from serve_portfolio import Handler, ThreadingHTTPServer, SITE_ROOT

if __name__ == "__main__":
    server = ThreadingHTTPServer(("127.0.0.1", 8082), Handler)
    print(f"Serving {SITE_ROOT} at http://127.0.0.1:8082/My_Portfolio/")
    server.serve_forever()
