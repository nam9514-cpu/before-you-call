# 부르기 전에

문이 잠기거나 하수구가 막혔을 때, 사람을 부르기 전 30초 동안 볼 화면입니다.
**https://before-you-call.pages.dev**

1. 돈 안 드는 조치부터
2. 전화에서 그대로 말할 문장
3. 전화에서 들은 값을 AI 서비스들이 말한 값에 대어 보기

값은 시세 조사가 아닙니다. 한국어 AI 서비스 답에 적힌 문장을 그대로 옮긴 것이고, 문장마다 어느 AI가 어느 주에 한 말인지와 원문 링크를 답니다.
AI 답에 적힌 전화번호는 확인할 수 없어 싣지 않습니다.

## 실행

Python 3 만 있으면 됩니다(설치할 패키지 없음).

```bash
python3 app/build.py
python3 -m http.server 8765 --directory app/site
```

데이터를 새로 받으려면 GenRank API 키를 환경 변수 `GENRANK_API_KEY` 에 넣고:

```bash
python3 app/extract.py
python3 app/build.py
```

`app/content.py` 에 적은 인용문이 받아 온 원문에 글자 그대로 없으면 추출이 멈춥니다.

## 쓰는 API

- `GET https://www.genrank.com/api/v2/questions/{slug}/results?language=ko`

응답은 `cache/` 에 저장해 같은 요청을 두 번 보내지 않습니다(`collect.py`, 하루 100회 한도 확인). 키는 저장소와 배포물에 없습니다. 방문자의 화면은 API를 부르지 않는 정적 페이지입니다.

## AI 도구 사용

코드, 화면, 안내 문장은 Claude(Claude Code)로 만들었습니다. 인용한 답은 각 페이지에 적힌 AI 서비스의 것입니다.

출처: [GenRank.com](https://www.genrank.com/ko-kr)
