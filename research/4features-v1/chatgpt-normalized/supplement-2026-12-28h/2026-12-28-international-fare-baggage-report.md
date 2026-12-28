# GPT 조사팀 — 국제운임·위탁수하물·필수수수료 교차검증

- 확인 시각: 2026-12-28T13:11:08+09:00
- 기준 main: 7219734e21d0f8b7f8ac88c0b70a671d478f5066
- Pickle 원본 가격표 blob: 4faefdcc63510cc38ca3ae3636f022eaa1d8cb8f
- Muse 원본 가격표 blob: 0ef9cfb4774c63375d5569ccef4781212c5511aa
- 목적: 2027-03-03 기준 Fukuoka/Osaka/Nagoya route observations 및 2027-03-02→03-03 KIX 1박 후보에서 위탁수하물과 필수 추가수수료의 운임종류별 차이를 공식 항공사 자료로 확인.

## 1. 경로 관측값은 팀별로 별도 보존

| 병원 후보 | 관측 경로/운항편 | 표시 왕복가 | 근거/상태 |
|---|---|---:|---|
| Baba/Lapis — Fukuoka | Pickle: ICN→FUK 06:30–07:55 Jeju Air, 귀국 시각 미확인 | ₩293,500 | Trip.com listing observed, final checkout 미확인 |
| Baba/Lapis — Fukuoka | Muse: 2026-12-25 운임 carry-forward | ₩290,388 | 12/28 재검증 아님, 귀국편 시각 미확인 |
| MIL/Slim Osaka — KIX | Pickle: Peach 07:30–09:15 + Air Busan 18:00–20:15 혼합 왕복 | ₩271,500 | Trip.com listing; 두 구간 항공사·운임종류 각각 대조 필요 |
| MIL/Slim Osaka — KIX | Muse: Peach MM712 07:30–09:15 / MM709 18:10–20:15 | ₩303,200 | 12/27 booking-selection-screen observation, carry-forward, 최종 결제 아님 |
| Slim Nagoya — NGO | Pickle: Jin Air 07:30–09:30, 귀국 시각 미확인 | ₩249,200 | listing observed; return time absent |
| Slim Nagoya — NGO | Muse: 12/25 carry-forward | ₩250,300 | 12/28 재검증 아님; return time absent |
| Osaka 1박 | Pickle: Jin Air 2027-03-02 20:40–22:25 출국, 3/3 귀국편 시각 미확인 | ₩267,700 | listing observed, final checkout 미확인 |

These are not the same bookings or even always the same outbound/return combinations. Do not merge the Pickle and Muse KIX prices (₩271,500 vs ₩303,200) or FUK/NGO carry-forward figures into a single representative price.

## 2. 항공사별 위탁수하물 규정 — 국제선

| 항공사 | 낮은 운임 | 상위 운임 | 기내 반입 |
|---|---|---|---|
| Peach | Minimum: 위탁 유료 | Standard/Standard Plus: 20kg급 1개 무료 | 2개 합계 7kg |
| Air Busan | Super Special/Promotion: 무료 위탁 없음 | Special/Regular: 15kg 무료 | 공식 페이지 요금/중량 세부 확인 필요 |
| Jeju Air | BASIC: 무료 위탁 없음 | STANDARD: 15kg; BIZ LITE: 30kg | 10kg |
| Jin Air | 해당 목록의 운임종류 미확인. 공식 구형 국제운송약관의 일반 국제선 허용량은 15kg(특정 tariff 예외) | 예약내역/전자항공권 확인 필요 | 구형 약관상 10kg 1개 |
| Trinity Airways | Event: 0kg; Smart: 15kg | Regular: 20kg; Business: 30kg | Smart/Regular/Event: 가방+개인물품 합계 10kg |

### Peach 세부

- 대상 Zone A는 ICN/GMP↔KIX/NGO 노선이다.
- Minimum은 첫 위탁 1개부터 유료; Standard/Standard Plus는 첫 1개 무료, 2~5번째는 유료. 무료/유료 모두 1개 최대 20kg, 3변 합 203cm. 1인 최대 5개·총 100kg.
- 한국 출발 국제선 온라인 예약에서 Minimum 발권수수료 KRW 7,000/인/구간, Standard/Standard Plus 무료. 온라인 신규 예약 서비스 수수료는 없음; 콜센터 신규 예약 KRW 32,000/구간, 공항 카운터 KRW 48,000/구간. 따라서 온라인 직접구매인지 판매처 구매인지, 정확한 운임종류에 따라 달라짐.
- 위탁수하물 금액은 route zone과 구매 경로에 따라 달라진다. 공식 한국 페이지의 dynamic table cells에서 현재 노선별 정확한 원화 값이 추출되지 않아 고정 비용으로 쓰지 않았다.

### Air Busan 세부

- 국제선 Super Special/Promotion fare는 무료 위탁 0kg, Special/Regular는 성인 15kg 무료. 최대 크기 203cm(3변 합).
- Pickle 혼합 왕복은 outbound Peach, inbound Air Busan이므로 각 구간별 별도 allowance가 적용된다. Air Busan 귀국 구간 fare family가 기록되지 않아 15kg을 보장하지 않는다.

### Jeju Air 세부

- 2025-05-29부터 FLY→BASIC, FLYBAG→STANDARD로 명칭 변경.
- BASIC 10kg 기내수하물만 포함, 무료 위탁 없음. STANDARD 위탁 15kg, BIZ LITE 30kg. 국제선 일반 노선의 위탁 수하물은 3변 합 158cm 이내, 1개 32kg 이하.
- Pickle의 FUK Jeju fare observation은 운임 family를 기록하지 않아 위탁 무료 포함 여부는 미확인.

### Jin Air 세부

- 공식 국제여객운송약관 Rev.8(2022-10-30)은 특별 tariff가 별도로 정한 경우를 제외하면 성인/소아 국제선 무료 위탁 15kg(미주/대양주 등은 별도 조건), 기내수하물 10kg 1개를 명시한다.
- 문서 자체가 구형이므로 2027 출발 시 실제 전자항공권/예약 확인서에 표시된 allowance를 최종 기준으로 확인해야 한다. Pickle/Muse listing은 fare family와 checked bag allowance를 식별하지 못한다.

### Trinity Airways 세부

- 공식 수하물 규정의 별도 지정 노선이 아닌 일반 국제선 표에서 Event fare 무료 위탁 없음, Smart 15kg, Regular 20kg, Business 30kg.
- 2026-10-25 이후 일부 노선별 감량 공지가 따로 있으므로 실제 노선과 운임종류를 확인해야 한다. Fukuoka는 페이지 표의 국가별 특례노선으로 따로 열거되지 않지만 예약확인서의 적용 조건을 최종 확인한다.
- Trip.com FUK ₩318,000 레코드는 'checked baggage' filter와 동일한 최저가로 기록되었지만 정확한 fare family/허용 kg은 확인되지 않았다.

## 3. 세금·유류할증료·예약 수수료 판정

- Pickle Trip.com listing records는 공항세와 유류할증료가 표시 금액에 포함됐다고 기록한다. 이는 검색 목록의 표시 범위이며, final checkout total을 봤다는 의미가 아니다.
- 위탁수하물은 운임종류별로 포함/미포함이 갈려 실제 필수 비용이 될 수 있다. 검색 결과의 '기내 수하물 포함'은 위탁수하물 포함 근거가 아니다.
- 좌석 지정은 선택 옵션일 수 있으므로 기본 총액에 자동으로 더하지 않는다.
- Trip.com/카드 결제의 추가 플랫폼·결제 수수료가 최종 checkout에서 확인되지 않았으므로 null 유지.
- 실제 checkout·예약·발권은 수행하지 않았으므로 finalPrice는 전부 null.

## 4. 정규화 적용 및 총액 순위

- 혼합항공사 왕복은 outbound와 inbound 각기 다른 항공사의 baggage policy를 적용한다. 한 편의 수하물 포함 여부를 왕복 전체에 복사하지 않는다.
- Peach minimum 또는 Air Busan promotion / Jeju BASIC 운임이면 위탁 비용 추가 가능. Standard/Standard Plus·Special/Regular·STANDARD/BIZ LITE 등 상위 운임은 일정 무게 위탁이 포함될 수 있다.
- fare family가 확인되지 않은 기존 listing은 `checkedBaggageStatus=unknown_fare_family`로 유지한다. 수하물 비용을 0원으로 간주하지 않는다.
- Pickle/Muse route fare observations are date/time/route/booking-stage mismatched; do not collapse into one route or merge subtotals.
- 실제 좌석/운항일, 위탁수하물 allowance 및 추가 수수료, platform/card fee 모두 final checkout으로 확인되지 않았다. complete international transport total 0건; lowest-cost ranking 없음.

## 5. 공식 출처

- Peach fare types: https://www.flypeach.com/kr/lm/fares/fare_type
- Peach fees and charges (Korea): https://www.flypeach.com/kr/lm/fares/fees_and_charges
- Peach checked baggage FAQ: https://cs.flypeach.com/hc/ko/articles/4659210434846-%EC%9C%84%ED%83%81%EC%88%98%ED%95%98%EB%AC%BC-%EC%9A%94%EA%B8%88%EC%97%90-%EB%8C%80%ED%95%B4-%EC%95%8C%EB%A0%A4%EC%A3%BC%EC%84%B8%EC%9A%94
- Air Busan baggage: https://en.airbusan.com/content/common/service/baggage/
- Jeju Air international fare benefits: https://www.jejuair.net/en/prepare/fare/internationalBenefit.do
- Jeju Air baggage: https://www.jejuair.net/en/linkService/boardingProcessGuide/cabinBaggage.do
- Jin Air international carriage terms: https://files.jinair.com/eForm/%EA%B5%AD%EC%A0%9C%EC%97%AC%EA%B0%9D%EC%9A%B4%EC%86%A1%EC%95%BD%EA%B4%80_KOR.pdf
- Trinity baggage: https://www.trinityairways.com/app/serviceInfo/contents/1148?langCode=en-US&regionCode=US
- Trinity updated allowance notice: https://www.trinityairways.com/app/customerCenter/notice/retrieve/12620

## 6. 남은 미확인

1. Each selected flight segment's exact fare family and ticketed free checked baggage kg.
2. Current checkout final total including any baggage add-on, payment/platform fees, and optional seat selection.
3. 2027-03-03 return times / actual operating schedule and available seats for FUK/NGO corridors.
4. If using Peach + Air Busan split carriers, verify separate baggage fees and whether baggage interline is unavailable; separate bookings may require collection/re-check.