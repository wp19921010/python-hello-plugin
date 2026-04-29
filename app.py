import json
import os
from http.server import BaseHTTPRequestHandler, HTTPServer


PLUGIN_NAME = "python-hello-plugin"


class Handler(BaseHTTPRequestHandler):
    def _write_json(self, status_code: int, payload: dict) -> None:
        body = json.dumps(payload).encode("utf-8")
        self.send_response(status_code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self) -> None:  # noqa: N802
        if self.path == "/":
            self._write_json(
                200,
                {
                    "plugin": PLUGIN_NAME,
                    "status": "ok",
                    "message": "hello from dockerized python plugin",
                },
            )
            return

        if self.path == "/health":
            self._write_json(
                200,
                {
                    "ok": True,
                    "plugin": PLUGIN_NAME,
                },
            )
            return

        self._write_json(
            404,
            {
                "ok": False,
                "error": "not_found",
                "path": self.path,
            },
        )

    def log_message(self, format: str, *args) -> None:
        return


def main() -> None:
    port = int(os.getenv("PORT", "8000"))
    server = HTTPServer(("0.0.0.0", port), Handler)
    print(f"{PLUGIN_NAME} listening on 0.0.0.0:{port}")
    server.serve_forever()


if __name__ == "__main__":
    main()
