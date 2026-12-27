"""가짜 서버로 수집기를 시험한다: python3 test_collect.py"""
import http.server
import json
import os
import tempfile
import threading

HITS = []


class Fake(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        HITS.append((self.path, self.headers["Authorization"]))
        if self.path.startswith("/missing"):
            self.send_response(404)
            self.end_headers()
            return
        self.send_response(200)
        self.end_headers()
        self.wfile.write(json.dumps({"ok": True}).encode())

    def log_message(self, *args):
        pass


server = http.server.HTTPServer(("127.0.0.1", 0), Fake)
threading.Thread(target=server.serve_forever, daemon=True).start()
os.environ.update(
    GENRANK_BASE=f"http://127.0.0.1:{server.server_port}",
    GENRANK_CACHE=tempfile.mkdtemp(),
    GENRANK_INTERVAL="0",
)
import collect  # noqa: E402  (환경변수를 먼저 정해야 한다)

assert collect.get("/categories?language=ko", key="test") == {"ok": True}
assert collect.get("/categories?language=ko", key="test") == {"ok": True}
assert len(HITS) == 1, "두 번째는 캐시에서 읽어야 한다"
assert HITS[0][1] == "Bearer test"
try:
    collect.get("/missing", key="test")
    raise AssertionError("404 는 오류여야 한다")
except RuntimeError as error:
    assert "404" in str(error)
assert collect.used_today() == 2
collect.DAILY_LIMIT = 2
try:
    collect.get("/other", key="test")
    raise AssertionError("한도를 넘으면 멈춰야 한다")
except RuntimeError as error:
    assert "한도" in str(error)
assert len(HITS) == 2
server.shutdown()
print("통과")
