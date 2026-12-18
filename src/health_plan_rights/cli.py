"""CLI + local server for ARA 1538."""
import json
import sys
from http.server import BaseHTTPRequestHandler, HTTPServer

from .core import DEMO, analyze, chart_svg
from .web import PAGE

TITLES = {"en": "ARA 1538 — Health Plan Rights (demo, 2026-12-18)",
          "pt": "ARA 1538 — Direitos do Plano de Saúde (demo, 2026-12-18)",
          "es": "ARA 1538 — Derechos del Plan de Salud (demo, 2026-12-18)"}

def show(summary, lang="en"):
    print(TITLES.get(lang, TITLES["en"]))
    print(f"headline {summary['headline']} · status {summary['status']}")
    for m in summary["metrics"]:
        print(f"- {m['label']}: {m['value']}")
    for r in summary["rows"]:
        print(f"  * {r['name']} — {r['detail']} [{r['status']}]")
    print("actions: " + ", ".join(summary["actions"]))

class Handler(BaseHTTPRequestHandler):
    def _send(self, code, ctype, body):
        data = body.encode()
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)
    def do_GET(self):
        if self.path == "/api/health":
            self._send(200, "application/json", '{"ok":true,"agente":"ara1538","porta":15380}')
        elif self.path == "/api/demo":
            self._send(200, "application/json", json.dumps(analyze(DEMO)))
        elif self.path in ("/", "/index.html"):
            self._send(200, "text/html; charset=utf-8", PAGE)
        else:
            self._send(404, "application/json", '{"error":"not found"}')
    def do_POST(self):
        if self.path != "/api/analyze":
            return self._send(404, "application/json", '{"error":"not found"}')
        try:
            length = int(self.headers.get("Content-Length", 0))
            data = json.loads(self.rfile.read(length) or b"{}")
            self._send(200, "application/json", json.dumps(analyze(data)))
        except Exception as exc:
            self._send(400, "application/json", json.dumps({"error": str(exc)}))
    def log_message(self, *args):
        pass

def main(argv=None):
    args = list(sys.argv[1:] if argv is None else argv)
    lang = args[args.index("--lang") + 1] if "--lang" in args else "en"
    cmd = args[0] if args else "demo"
    try:
        if cmd in ("--version", "version"):
            print("ara1538 1.0.0")
        elif cmd == "demo":
            show(analyze(DEMO), lang)
        elif cmd == "analyze":
            if len(args) < 2:
                print("usage: ara1538 analyze exemplo/input.json", file=sys.stderr); return 2
            with open(args[1]) as f:
                show(analyze(json.load(f)), lang)
        elif cmd == "grafico":
            out = args[1] if len(args) > 1 else "assets/grafico.svg"
            with open(out, "w") as f:
                f.write(chart_svg(analyze(DEMO)))
            print("wrote", out)
        elif cmd == "serve":
            print("ARA 1538 Health Plan Rights at http://127.0.0.1:15380")
            HTTPServer(("127.0.0.1", 15380), Handler).serve_forever()
        else:
            print("commands: demo | analyze <file.json> | grafico [out.svg] | serve | --version [--lang en|pt|es]", file=sys.stderr)
            return 2
    except (ValueError, KeyError) as exc:
        print(exc, file=sys.stderr); return 1
    return 0
