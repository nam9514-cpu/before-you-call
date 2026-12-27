"""data.json → site/ 정적 페이지. 사용: SITE_URL=https://... python3 build.py"""
import html, json, os, pathlib, shutil

HERE = pathlib.Path(__file__).parent
OUT = HERE / "site"
URL = os.environ.get("SITE_URL", "").rstrip("/")
DATA = json.loads((HERE / "data.json").read_text())
GR = "https://www.genrank.com/ko-kr/q/"
e = html.escape


def won(low, high):
    if high is None:
        return f"{low}만 원부터"
    return f"{low}만 원 안팎" if low == high else f"{low}~{high}만 원"


def page(path, title, desc, body):
    canonical = f'<link rel="canonical" href="{URL}/{path}"><meta property="og:url" content="{URL}/{path}">' if URL else ""
    og = f'<meta property="og:image" content="{URL}/og.png">' if URL else ""
    depth = path.count("/")
    root = "../" * depth
    doc = f"""<!doctype html><html lang="ko"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title><meta name="description" content="{e(desc)}">
<meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}">{og}{canonical}
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Black+Han+Sans&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{root}style.css"></head><body>
<header><a href="{root or './'}">부르기 전에</a></header>
<main>{body}</main>
<footer><p>값과 문장은 AI 서비스의 답을 그대로 옮긴 것입니다. 시세 조사나 품질 순위가 아니며 맞다고 보증하지 않습니다.</p>
<p>출처: <a href="https://www.genrank.com/ko-kr">GenRank.com</a></p></footer>
<script src="{root}app.js"></script></body></html>"""
    target = OUT / path / "index.html"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(doc)


def situation_page(s):
    free = "".join(f"<li>{e(x)}</li>" for x in s["free"])
    quotes = "".join(
        f"""<li data-low="{q['low']}" data-high="{q['high'] or ''}" data-what="{e(q['what'])}">
<p class="won">{won(q['low'], q['high'])}</p><p class="what">{e(q['what'])}</p>
<blockquote>{e(q['quote'])}</blockquote>
<p class="who">{e(q['ai'])}의 답 · {q['week']} 주 측정 · <a href="{GR}{q['slug']}">GenRank.com에서 원문</a></p></li>"""
        for q in s["quotes"])
    related = "".join(
        f'<li><a href="../q/{slug}/">“{e(DATA["questions"][slug]["text"])}”에 AI들이 한 답</a></li>'
        for slug in s["slugs"] if DATA["questions"][slug]["answers"])
    body = f"""<h1>{e(s['button'])}</h1>
<section><h2><span>1</span> 부르기 전에, 돈 안 드는 것</h2><ol class="free">{free}</ol></section>
<section><h2><span>2</span> 전화해서 이렇게 말합니다</h2><p class="say" id="say">{e(s['say'])}</p>
<button type="button" data-copy="say">말할 내용 복사</button></section>
<section><h2><span>3</span> 부른 값을 적어 보세요</h2>
<form id="check"><label for="amount">전화에서 들은 값</label>
<input id="amount" inputmode="decimal" autocomplete="off" placeholder="7"><span>만 원</span><button>대어 보기</button></form>
<div id="verdict" aria-live="polite"></div></section>
<section><h2>AI가 말한 값</h2><ul class="quotes">{quotes}</ul></section>
<nav><ul>{related}</ul></nav>"""
    page(f"{s['key']}/", f"{s['button']} — 부르기 전에 확인할 것과 값", f"{s['button']}. 돈 안 드는 방법부터, 전화에서 할 말, AI가 답한 값까지.", body)


def question_page(slug, q):
    rows = "".join(
        f"""<li><h2>{e(a['ai'])}</h2><p class="tags">{'값을 말함' if a['price'] else '값을 말하지 않음'}{' · 전화번호를 적음(확인 안 된 번호라 옮기지 않음)' if a['phone'] else ''}</p>
<p>{e(a['excerpt'])}</p></li>""" for a in q["answers"])
    body = f"""<h1 class="small">“{e(q['text'])}”</h1><p>{q['week']} 주에 AI 서비스에 물어 받은 답의 첫머리입니다.
<a href="{GR}{slug}">GenRank.com에서 전체 답과 출처 보기</a></p><ul class="answers">{rows}</ul>"""
    page(f"q/{slug}/", f"{q['text']} — AI들이 한 답", f"“{q['text']}”에 AI {len(q['answers'])}곳이 어떻게 답했는지.", body)


def index_page():
    answers = [a for q in DATA["questions"].values() for a in q["answers"]]
    priced = sum(a["price"] for a in answers)
    phoned = sum(a["phone"] for a in answers)
    buttons = "".join(f'<li><a href="{s["key"]}/">{e(s["button"])}</a></li>' for s in DATA["situations"])
    body = f"""<h1>사람을 부르기 전에<br>30초만.</h1>
<p class="lead">지금 무슨 일인가요?</p><ul class="pick">{buttons}</ul>
<section class="fact"><h2>급할 때 AI에게 물으면</h2>
<p>이런 상황의 질문 답 <b>{len(answers)}개</b> 가운데 값을 조금이라도 말한 답은 <b>{priced}개</b>였습니다.
전화번호를 적은 답은 <b>{phoned}개</b>인데, 확인할 수 없어 여기에는 옮기지 않았습니다.</p></section>"""
    page("", "부르기 전에 — 문 잠김·누수·하수구, 사람 부르기 전 30초", "급할 때 돈 안 드는 방법, 전화에서 할 말, AI가 답한 값을 한 화면에.", body)


def main():
    shutil.rmtree(OUT, ignore_errors=True)
    OUT.mkdir()
    for name in ("style.css", "app.js", "og.png"):
        shutil.copy(HERE / name, OUT / name)
    index_page()
    paths = [""]
    for s in DATA["situations"]:
        situation_page(s)
        paths.append(f"{s['key']}/")
    for slug, q in DATA["questions"].items():
        if q["answers"]:
            question_page(slug, q)
            paths.append(f"q/{slug}/")
    if URL:
        urls = "".join(f"<url><loc>{URL}/{p}</loc></url>" for p in paths)
        (OUT / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>')
        (OUT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {URL}/sitemap.xml\n")
    print(len(paths), "쪽")


if __name__ == "__main__":
    main()
