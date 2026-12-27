#!/usr/bin/env python3
"""GenRank API v2 수집기 — 받은 응답은 파일로 저장하고 다시 쓴다.

한도: 분 10회 · 하루 100회 · 월 1,000회. 그래서 캐시가 먼저다.
키는 GENRANK_API_KEY 환경변수, 없으면 macOS 키체인(genrank-api)에서 읽는다. 화면에 찍지 않는다.

사용: python3 collect.py '/categories?language=ko' [경로 ...]
"""
import datetime
import hashlib
import json
import os
import pathlib
import subprocess
import sys
import time
import urllib.error
import urllib.request

BASE = os.environ.get("GENRANK_BASE", "https://www.genrank.com/api/v2")
CACHE = pathlib.Path(os.environ.get("GENRANK_CACHE", pathlib.Path(__file__).parent / "cache"))
MIN_INTERVAL = float(os.environ.get("GENRANK_INTERVAL", "6.5"))
DAILY_LIMIT = 100


def api_key():
    key = os.environ.get("GENRANK_API_KEY")
    if key:
        return key
    r = subprocess.run(
        ["security", "find-generic-password", "-s", "genrank-api", "-w"],
        capture_output=True, text=True,
    )
    if r.returncode != 0:
        sys.exit("API 키가 없습니다. 현욱씨-할-일.md 의 2번을 먼저 하세요.")
    return r.stdout.strip()


def cache_path(path):
    return CACHE / (hashlib.sha256(path.encode()).hexdigest()[:20] + ".json")


def used_today():
    log = CACHE / "calls.log"
    if not log.exists():
        return 0
    today = datetime.date.today().isoformat()
    return sum(1 for line in log.read_text().splitlines() if line.startswith(today))


def get(path, key=None, refresh=False):
    """path 의 응답 JSON 을 돌려준다. 캐시가 있으면 호출하지 않는다."""
    target = cache_path(path)
    if target.exists() and not refresh:
        return json.loads(target.read_text())["body"]
    if used_today() >= DAILY_LIMIT:
        raise RuntimeError("오늘 호출 한도(100회)를 다 썼습니다.")
    CACHE.mkdir(parents=True, exist_ok=True)
    request = urllib.request.Request(
        BASE + path, headers={"Authorization": f"Bearer {key or api_key()}", "User-Agent": "genrank-contest-client"}
    )
    stamp = datetime.datetime.now().isoformat(timespec="seconds")
    with (CACHE / "calls.log").open("a") as log:
        log.write(f"{stamp} {path}\n")
    time.sleep(MIN_INTERVAL)
    try:
        with urllib.request.urlopen(request, timeout=30) as response:
            body = json.load(response)
    except urllib.error.HTTPError as error:
        raise RuntimeError(f"HTTP {error.code} — {path}") from error
    target.write_text(json.dumps({"path": path, "fetched": stamp, "body": body}, ensure_ascii=False))
    return body


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    for p in sys.argv[1:]:
        print(json.dumps(get(p), ensure_ascii=False)[:2000])
