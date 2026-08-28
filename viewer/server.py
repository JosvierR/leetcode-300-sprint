"""Local LeetCode-style study viewer for the 300-problem repository."""

from __future__ import annotations

import argparse
import json
import mimetypes
import re
import sys
import threading
import webbrowser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import unquote, urlparse

ROOT = Path(__file__).resolve().parent.parent
STATIC = Path(__file__).resolve().parent / "static"
PROBLEMS_PATH = ROOT / "problems.json"

if str(Path(__file__).resolve().parent) not in sys.path:
    sys.path.insert(0, str(Path(__file__).resolve().parent))

from readme_html import markdown_to_html  # noqa: E402

_problems_cache: list[dict] | None = None
_problems_mtime: float | None = None

ALLOWED_STATUSES = {"TODO", "ATTEMPTED", "REVIEW", "SOLVED", "MASTERED"}
MAX_CODE_BYTES = 400_000


def load_problems() -> list[dict]:
    global _problems_cache, _problems_mtime
    mtime = PROBLEMS_PATH.stat().st_mtime
    if _problems_cache is None or _problems_mtime != mtime:
        _problems_cache = json.loads(PROBLEMS_PATH.read_text(encoding="utf-8"))
        _problems_mtime = mtime
    return _problems_cache


def invalidate_cache() -> None:
    global _problems_cache, _problems_mtime
    _problems_cache = None
    _problems_mtime = None


def problem_by_sprint(sprint: int) -> dict | None:
    for problem in load_problems():
        if int(problem["sprintNumber"]) == sprint:
            return problem
    return None


def is_placeholder(code: str) -> bool:
    text = code.strip()
    if not text:
        return True
    if re.search(r"^\s*(class|def) ", text, re.MULTILINE):
        return False
    return "Status: TODO" in text


def readme_status(readme: str) -> str:
    match = re.search(r"^Personal Status:\s*([A-Za-z]+)\s*$", readme, re.MULTILINE)
    if not match:
        return "TODO"
    status = match.group(1).upper()
    return status if status in ALLOWED_STATUSES else "TODO"


def set_readme_status(readme: str, status: str) -> str:
    if re.search(r"^Personal Status:\s*[A-Za-z]+\s*$", readme, re.MULTILINE):
        return re.sub(
            r"^Personal Status:\s*[A-Za-z]+\s*$",
            f"Personal Status: {status}",
            readme,
            count=1,
            flags=re.MULTILINE,
        )
    return f"Personal Status: {status}\n\n{readme}"


def enrich_problem(problem: dict) -> dict:
    folder = ROOT / problem["relDir"]
    readme = (folder / "README.md").read_text(encoding="utf-8")
    mine = (folder / "my_solution.py").read_text(encoding="utf-8")
    enriched = dict(problem)
    enriched["personalStatus"] = readme_status(readme)
    enriched["hasMine"] = not is_placeholder(mine)
    return enriched


def save_mine(problem: dict, code: str, status: str | None) -> dict:
    folder = (ROOT / problem["relDir"]).resolve()
    mine_path = (folder / "my_solution.py").resolve()
    readme_path = (folder / "README.md").resolve()
    if folder not in mine_path.parents or folder not in readme_path.parents:
        raise ValueError("Invalid problem path")
    mine_path.write_text(code.replace("\r\n", "\n"), encoding="utf-8")
    readme = readme_path.read_text(encoding="utf-8")
    next_status = status if status in ALLOWED_STATUSES else readme_status(readme)
    readme_path.write_text(set_readme_status(readme, next_status), encoding="utf-8")
    invalidate_cache()
    updated = dict(problem)
    updated["personalStatus"] = next_status
    updated["hasMine"] = not is_placeholder(code)
    return updated


def categories(problems: list[dict]) -> list[dict]:
    seen: list[dict] = []
    counts: dict[str, int] = {}
    for problem in problems:
        name = problem["category"]
        if name not in counts:
            seen.append({"name": name, "slug": problem["categorySlug"]})
            counts[name] = 0
        counts[name] += 1
    for item in seen:
        item["count"] = counts[item["name"]]
    return seen


def read_problem_payload(problem: dict) -> dict:
    folder = ROOT / problem["relDir"]
    readme = (folder / "README.md").read_text(encoding="utf-8")
    reference = (folder / "reference_solution.py").read_text(encoding="utf-8")
    mine = (folder / "my_solution.py").read_text(encoding="utf-8")
    meta = dict(problem)
    meta["personalStatus"] = readme_status(readme)
    meta["hasMine"] = not is_placeholder(mine)
    return {
        "problem": meta,
        "readme": readme,
        "readmeHtml": markdown_to_html(readme),
        "reference": reference,
        "mine": mine,
    }


def send_json(handler: BaseHTTPRequestHandler, payload: object, status: int = 200) -> None:
    body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
    handler.send_response(status)
    handler.send_header("Content-Type", "application/json; charset=utf-8")
    handler.send_header("Cache-Control", "no-store")
    handler.send_header("Content-Length", str(len(body)))
    handler.end_headers()
    handler.wfile.write(body)


def send_bytes(
    handler: BaseHTTPRequestHandler,
    body: bytes,
    content_type: str,
    status: int = 200,
) -> None:
    handler.send_response(status)
    handler.send_header("Content-Type", content_type)
    handler.send_header("Cache-Control", "no-store")
    handler.send_header("Content-Length", str(len(body)))
    handler.end_headers()
    handler.wfile.write(body)


def send_file(handler: BaseHTTPRequestHandler, path: Path) -> None:
    if not path.is_file():
        send_bytes(handler, b"Not found", "text/plain; charset=utf-8", 404)
        return
    data = path.read_bytes()
    mime, _ = mimetypes.guess_type(str(path))
    if path.suffix == ".js":
        mime = "application/javascript; charset=utf-8"
    elif path.suffix == ".css":
        mime = "text/css; charset=utf-8"
    elif path.suffix == ".html":
        mime = "text/html; charset=utf-8"
    else:
        mime = mime or "application/octet-stream"
    send_bytes(handler, data, mime)


class ViewerHandler(BaseHTTPRequestHandler):
    server_version = "LeetCode300Viewer/1.0"

    def log_message(self, format: str, *args: object) -> None:
        sys.stderr.write("%s - %s\n" % (self.address_string(), format % args))

    def do_GET(self) -> None:  # noqa: N802
        parsed = urlparse(self.path)
        path = unquote(parsed.path)

        if path == "/api/health":
            problems = load_problems()
            send_json(self, {"ok": True, "total": len(problems), "root": str(ROOT)})
            return

        if path == "/api/problems":
            problems = [enrich_problem(item) for item in load_problems()]
            send_json(
                self,
                {
                    "total": len(problems),
                    "problems": problems,
                    "categories": categories(problems),
                },
            )
            return

        if path.startswith("/api/problems/"):
            raw = path[len("/api/problems/") :].strip("/")
            if not raw.isdigit():
                send_json(self, {"error": "Invalid sprint number"}, 400)
                return
            sprint = int(raw)
            problem = problem_by_sprint(sprint)
            if problem is None:
                send_json(self, {"error": f"Problem {sprint} not found"}, 404)
                return
            try:
                send_json(self, read_problem_payload(problem))
            except FileNotFoundError as exc:
                send_json(self, {"error": str(exc)}, 404)
            return

        if path == "/favicon.ico":
            svg = (
                b'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32">'
                b'<rect width="32" height="32" rx="6" fill="#7ee0a6"/>'
                b'<text x="16" y="22" text-anchor="middle" font-size="11" '
                b'font-family="Arial" font-weight="700" fill="#062012">AC</text></svg>'
            )
            send_bytes(self, svg, "image/svg+xml")
            return

        if path == "/" or path == "/index.html":
            send_file(self, STATIC / "index.html")
            return

        if path.startswith("/static/"):
            rel = path[len("/static/") :]
            candidate = (STATIC / rel).resolve()
            if not str(candidate).startswith(str(STATIC.resolve())):
                send_bytes(self, b"Forbidden", "text/plain; charset=utf-8", 403)
                return
            send_file(self, candidate)
            return

        send_bytes(self, b"Not found", "text/plain; charset=utf-8", 404)

    def do_POST(self) -> None:  # noqa: N802
        parsed = urlparse(self.path)
        path = unquote(parsed.path)
        match = re.fullmatch(r"/api/problems/(\d+)/mine", path)
        if not match:
            send_json(self, {"error": "Not found"}, 404)
            return
        sprint = int(match.group(1))
        problem = problem_by_sprint(sprint)
        if problem is None:
            send_json(self, {"error": f"Problem {sprint} not found"}, 404)
            return
        length = int(self.headers.get("Content-Length", "0") or 0)
        if length <= 0 or length > MAX_CODE_BYTES:
            send_json(self, {"error": "Invalid payload size"}, 400)
            return
        try:
            payload = json.loads(self.rfile.read(length).decode("utf-8"))
        except (json.JSONDecodeError, UnicodeDecodeError):
            send_json(self, {"error": "Invalid JSON"}, 400)
            return
        code = payload.get("code")
        if not isinstance(code, str):
            send_json(self, {"error": "code must be a string"}, 400)
            return
        status = payload.get("status")
        if status is not None and status not in ALLOWED_STATUSES:
            send_json(self, {"error": "Invalid status"}, 400)
            return
        try:
            updated = save_mine(problem, code, status)
        except (OSError, ValueError) as exc:
            send_json(self, {"error": str(exc)}, 500)
            return
        send_json(
            self,
            {
                "ok": True,
                "personalStatus": updated["personalStatus"],
                "hasMine": updated["hasMine"],
            },
        )


def main() -> int:
    parser = argparse.ArgumentParser(description="Serve the LeetCode 300 study viewer.")
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", type=int, default=8765)
    parser.add_argument("--no-browser", action="store_true")
    args = parser.parse_args()

    problems = load_problems()
    if len(problems) != 300:
        print(f"warning: expected 300 problems, found {len(problems)}", file=sys.stderr)

    httpd = None
    chosen = args.port
    last_error = None
    for port in range(args.port, args.port + 12):
        try:
            httpd = ThreadingHTTPServer((args.host, port), ViewerHandler)
            chosen = port
            break
        except OSError as exc:
            last_error = exc
    if httpd is None:
        raise SystemExit(f"Could not bind a port starting at {args.port}: {last_error}")
    url = f"http://{args.host}:{chosen}/"
    print("answerscode viewer", flush=True)
    print(f"Problems: {len(problems)}", flush=True)
    print(f"Open: {url}", flush=True)
    if not args.no_browser:
        threading.Timer(0.6, lambda: webbrowser.open(url)).start()
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\nStopped")
        httpd.server_close()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
