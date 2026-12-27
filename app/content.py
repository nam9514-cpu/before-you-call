"""사람이 고른 내용. 인용문(quote)은 AI 답 원문에 글자 그대로 있어야 빌드된다."""

# 값: (질문 slug, 모델 id, 원문 일부, 낮은 값, 높은 값, 무엇의 값)  — 만원
SITUATIONS = [
    {
        "key": "lockout", "button": "문이 잠겼다",
        "slugs": ["home-locksmith-best-general-2", "home-locksmith-best-general-3"],
        "free": [
            "집 안에 아이·노약자가 혼자 있거나 가스불이 켜져 있으면 값을 따지지 말고 119.",
            "아파트·오피스텔은 관리사무소나 경비실, 세 들어 살면 집주인에게 먼저 전화합니다. 비상키가 있을 수 있습니다.",
            "도어락 건전지가 다 된 것 같으면 바깥쪽 비상 전원 단자를 찾아봅니다. 9V 건전지를 대는 모델이 많습니다.",
        ],
        "say": "현관문이 잠겼어요. 몇 분 뒤에 오시나요? 출장비까지 합친 총액이 얼마인가요? 문이나 도어락을 부숴야 하면 하기 전에 금액부터 말씀해 주세요.",
        "quotes": [
            ("home-locksmith-best-general-2", "serpapi/google-ai-overview", "국산 일반 도어락 개문은 보통 평일 낮 기준 3만 원 내외", 3, 3, "평일 낮에 문 여는 값"),
            ("home-locksmith-best-general-2", "serpapi/google-ai-overview", "5만 원에서 10만 원 이상까지 비용이 변동될 수 있습니다", 5, 10, "심야·새벽, 디지털 도어락, 분해할 때"),
        ],
    },
    {
        "key": "tire", "button": "타이어가 펑크 났다",
        "slugs": ["tire-shops-quick-tire-changes-flat-repairs-ko"],
        "free": [
            "갓길이면 비상등을 켜고 차에서 벗어나 안전한 곳에 섭니다.",
            "자동차보험에 긴급출동 특약이 있으면 펑크 수리나 견인이 포함될 수 있습니다. 보험 앱이나 증권에 적힌 번호로 겁니다.",
            "고속도로에서 차가 멈췄으면 한국도로공사 1588-2504 (가까운 안전지대까지 견인).",
        ],
        "say": "타이어가 펑크 났어요. 때우면 되는지 갈아야 하는지 보고 나서 결정하고 싶습니다. 때우는 값과 가는 값이 각각 얼마인가요?",
        "quotes": [
            ("tire-shops-quick-tire-changes-flat-repairs-ko", "@1", "비용도 보통 1만 원 내외로 저렴합니다", 1, 1, "못 박힌 단순 펑크 때우기"),
            ("tire-shops-quick-tire-changes-flat-repairs-ko", "@3", "일반적으로 1~2만 원대 전후", 1, 2, "타이어 안쪽에 패치 붙이기"),
        ],
    },
    {
        "key": "frozen", "button": "수도가 얼었다",
        "slugs": ["home-plumbing-best-frozen-pipe"],
        "free": [
            "끓는 물이나 불을 대지 않습니다. 미지근한 물수건이나 드라이어로 천천히 녹입니다.",
            "수도계량기가 얼거나 깨졌으면 관할 수도사업소에 먼저 연락합니다(서울은 120).",
            "아파트는 관리사무소에 다른 집도 얼었는지 물어봅니다. 공용 배관이면 개인이 부를 일이 아닐 수 있습니다.",
        ],
        "say": "수도가 얼었어요. 녹이는 기본 요금이 얼마인가요? 안 녹으면 돈을 받으시나요? 배관이 터진 것으로 보이면 고치기 전에 금액을 먼저 알려 주세요.",
        "quotes": [
            ("home-plumbing-best-frozen-pipe", "@0", "기본 통수 성공 시 5만원부터", 5, None, "얼음 녹이기(한 업체가 스스로 적은 값)"),
            ("home-plumbing-best-frozen-pipe", "@3", "일반적인 동결 배관 파열 수리비는 현장 상황에 따라 20만~30만 원 선", 20, 30, "얼어 터진 배관 고치기"),
        ],
    },
    {
        "key": "leak", "button": "물이 샌다",
        "slugs": ["home-plumbing-transactional-leak-detection", "plumbing-services-emergency-repairs-ko"],
        "free": [
            "계량기 옆 밸브를 잠급니다. 물을 다 잠갔는데 계량기가 돌면 새는 것입니다.",
            "아랫집에 물이 떨어지면 관리사무소에 알리고 사진을 찍어 둡니다.",
            "주택화재보험·일상생활배상책임 특약이 누수를 보장하는지 확인합니다. 공사 전에 물어야 합니다.",
        ],
        "say": "물이 새는 것 같아요. 탐지만 하는 값과 고치는 값을 따로 알려 주세요. 못 찾으면 탐지비를 내야 하나요? 바닥을 뜯기 전에 금액을 먼저 말씀해 주세요.",
        "quotes": [
            ("home-plumbing-transactional-leak-detection", "@0", "누수 탐지 평균은 건당 30만 원, 최저 15만 원·최고 80만 원", 15, 80, "누수 찾기(중개 플랫폼 거래값을 옮긴 것)"),
            ("home-plumbing-transactional-leak-detection", "@3", "기본 탐지(청음·공압): 15~30만 원", 15, 30, "소리·압력으로 찾기"),
        ],
    },
    {
        "key": "drain", "button": "하수구가 막혔다",
        "slugs": ["home-plumbing-transactional-drain-unblocking", "home-plumbing-best-drain-unblocking"],
        "free": [
            "물을 더 흘려 보내지 않습니다.",
            "여러 곳이 한꺼번에 막히거나 아랫집에도 문제가 있으면 관리사무소부터 — 공용 배관은 비용 내는 쪽이 다를 수 있습니다.",
            "거름망과 트랩에 낀 것은 손으로 빼 봅니다.",
        ],
        "say": "하수구가 막혔어요. 관통기만 써서 뚫리면 총액이 얼마인가요? 고압세척이나 내시경이 필요하다고 보시면 하기 전에 금액을 말씀해 주세요. 못 뚫으면 돈을 받으시나요?",
        "quotes": [
            ("home-plumbing-transactional-drain-unblocking", "@0", "싱크대나 욕실 단순 막힘은 대략 5만 원 안팎에서 시작합니다", 5, None, "단순 막힘 시작값"),
            ("home-plumbing-transactional-drain-unblocking", "@2", "업체 공개 요금표에선 단순 막힘이 대체로 **5만~7만 원부터**", 5, 7, "업체들이 내건 시작값"),
        ],
    },
    {
        "key": "power", "button": "전기가 나갔다",
        "slugs": ["home-electrical-best-leakage-repair"],
        "free": [
            "타는 냄새나 연기가 나면 119.",
            "우리 집만인지 이웃도 그런지 봅니다. 동네 정전이면 한전 123.",
            "분전반에서 내려간 차단기를 확인합니다. 젖은 손으로 만지지 말고, 다시 올려도 바로 내려가면 그대로 두고 사람을 부릅니다.",
        ],
        "say": "차단기가 자꾸 내려가요. 출장비와 점검비가 얼마인가요? 점검만 하고 안 고치면 얼마를 내나요? 부품을 바꾸기 전에 금액을 먼저 알려 주세요.",
        "quotes": [
            ("home-electrical-best-leakage-repair", "@0", "누전 수리 평균 비용이 5만~15만원 수준으로 적혀 있지만, 출처가 확실하지 않으니", 5, 15, "누전 수리(AI 스스로 출처가 불확실하다고 함)"),
            ("home-electrical-best-leakage-repair", "@1", "3만 원~10만 원 선으로 발생하며", 3, 10, "출장비(안 고쳐도 낼 수 있음)"),
        ],
    },
]
