"""캐시(또는 API)에서 화면에 쓸 발췌만 뽑아 data.json 으로 저장한다."""
import json, pathlib, re, sys
HERE = pathlib.Path(__file__).parent
sys.path.insert(0, str(HERE.parent))
import collect
from content import SITUATIONS

PHONE = re.compile(r"(?<!\d)(0\d{1,2}-\d{3,4}-\d{4}|1[568]\d{2}-\d{4})(?!\d)")
PRICE = re.compile(r"\d[\d,]*\s*(?:만\s*)?원")
ASK = re.compile(r"(어느 지역|지역[^.\n]{0,12}알려|지역이세요)")


def excerpt(text, size=180):
    plain = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", text)
    plain = re.sub(r"[#*|`>\\]+|\[\d+\]", " ", plain)
    plain = PHONE.sub("(번호 생략)", " ".join(plain.split()))
    return plain[:size].rstrip() + ("…" if len(plain) > size else "")


def main():
    questions = {}
    for situation in SITUATIONS:
        for slug in situation["slugs"]:
            r = collect.get(f"/questions/{slug}/results?language=ko")
            names = {m["model_id"]: m["name"] for m in r["models"]}
            questions[slug] = {"text": r["question"]["text"], "week": r["week_start"], "names": names, "raw": r["responses"]}
    out = {"situations": [], "questions": {}}
    for situation in SITUATIONS:
        quotes = []
        for slug, who, quote, low, high, what in situation["quotes"]:
            raw = questions[slug]["raw"]
            hit = raw[int(who[1:])] if who.startswith("@") else next(x for x in raw if x["model_id"] == who)
            if quote not in (hit["response_text"] or ""):
                sys.exit(f"원문에 없는 인용: {slug} {who} {quote}")
            quotes.append({"slug": slug, "ai": questions[slug]["names"][hit["model_id"]], "quote": quote.replace("**", ""),
                           "low": low, "high": high, "what": what, "week": questions[slug]["week"]})
        out["situations"].append({k: situation[k] for k in ("key", "button", "slugs", "free", "say")} | {"quotes": quotes})
    for slug, q in questions.items():
        answers = []
        for x in q["raw"]:
            if x["status"] != "ok":
                continue
            text = x["response_text"]
            answers.append({"ai": q["names"][x["model_id"]], "excerpt": excerpt(text), "price": bool(PRICE.search(text)),
                            "phone": bool(PHONE.search(text)), "ask": bool(ASK.search(text))})
        out["questions"][slug] = {"text": q["text"], "week": q["week"], "answers": answers}
    (HERE / "data.json").write_text(json.dumps(out, ensure_ascii=False, indent=1))
    all_answers = [a for q in out["questions"].values() for a in q["answers"]]
    print("질문", len(out["questions"]), "답", len(all_answers), "값", sum(a["price"] for a in all_answers),
          "번호", sum(a["phone"] for a in all_answers), "지역 되물음", sum(a["ask"] for a in all_answers))


if __name__ == "__main__":
    main()
