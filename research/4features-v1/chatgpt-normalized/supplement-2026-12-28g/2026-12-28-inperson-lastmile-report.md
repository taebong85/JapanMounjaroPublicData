# GPT 조사팀 — 대면 진료 9개 시나리오 병원 마지막 이동구간 검증

- 확인 시각: 2026-12-28T13:11:08+09:00
- 기준 main: 7219734e21d0f8b7f8ac88c0b70a671d478f5066
- 최신 공통 지침 blob: cf0437b4f6a78f62180db77e7bbe8b2884ecdcaf
- 원본 route crosswalk blob: acb159f523a096c05c9abc33d680d47846f6ff75

## 요약

| 시나리오 | 마지막 구간 | 왕복 요금/판정 |
|---|---|---:|
| Baba A | 텐진→Kasugabaru→Bus Center→Hoshimigaoka | ¥1,120 route candidate |
| Lapis A/B | Nishitetsu Fukuoka (Tenjin) Station에서 도보 1분 | 추가 ¥0 |
| MIL A/C | Namba→Shinsaibashi 지하철 후 도보 1분 | ¥380 (난바 거점 가정) |
| Slim Nagoya B/C | Nagoya Station→AND Beauty Nagoya 도보 4분 | 추가 ¥0 |
| Slim Osaka B/C | 예약 후 정확한 제휴병원 주소 확인 필요 | null |

## Baba A

공식 의료정보망은 Kasuga Hoshimigaoka 2-27 주소, Kasugabaru Station에서 Community Bus Yayoi로 Hoshimigaoka까지 간 뒤 도보 약 1분을 안내한다. 텐진 거점 성인 왕복 계산: 니시테츠 Fukuoka(Tenjin)-Kasugabaru ¥360×2=¥720(2026-04-01 운임 개정 적용), Kasugabaru→Kasuga Bus Center와 Bus Center→Hoshimigaoka 노선을 왕복 4회 탑승, 1회 ¥100×4=¥400. 합계 ¥1,120. 시간표는 2025/2026 게시 자료이므로 2027 방문일 시각·환승 대기는 재확인이 필요하다. 호텔 출발 이동비는 별도다.

## Lapis A/B

공식 클리닉 안내는 Nishitetsu Fukuoka (Tenjin) Station 남쪽 출구에서 도보 1분이다. 따라서 그 역에서 병원까지 추가 유료 교통은 없다. 공항↔Tenjin subway ¥260 편도(왕복 ¥520)는 기존 airport-to-city 일본현지교통 구간에 남기고, Lapis 마지막 구간에 중복하지 않는다. 숙소가 Tenjin 외 지역이면 호텔↔역 이동은 새로 계산해야 한다.

## MIL A/C

MIL 공식 access는 Shinsaibashi Station exit 7에서 도보 약 1분이다. Namba (Osaka Metro)↔Shinsaibashi는 0.9km, 편도 ¥190. 난바를 출발 거점으로 선택하면 왕복 ¥380. 이 금액은 KIX↔Namba Nankai airport line과 별도다. 숙소가 Shinsaibashi 주변이면 이 구간을 타지 않을 수 있으므로 거점 조건을 유지한다. 호텔배송료는 clinic pickup 비용과 합산하지 않는다.

## Slim Nagoya B/C — 경로 불일치 주의

슬림 공식 가이드는 나고야 제휴 지점을 AND Beauty Surgery Nagoya로 지정하고 Nagoya Station 인근이라고 안내한다. AND 공식 페이지는 Nagoya Station 또는 Kokusai Center에서 도보 약 4분. 역에서 병원까지 추가 유료 이동은 없다.

Centrair↔Meitetsu Nagoya는 Meitetsu 공식 검색 기준 편도 ¥980, 왕복 ¥1,960. Muse의 ¥1,960은 이 나고야 노선과 일치한다. 반면 Pickle에 기록된 ¥1,940 메모는 KIX↔Namba Nankai route로 확인되어 Osaka 노선이며 Slim Nagoya에 적용하면 안 된다. 두 원본 금액은 수정/삭제하지 않고 서로 다른 route observation으로 보존한다.

AND Beauty Nagoya의 공식 페이지들 사이에는 건물 층수가 3F와 5F로 다르게 표시되고, MHLW 의료정보망은 5F로 표기한다. 슬림클리닉은 예약 후 My Reservation에 나타나는 실제 병원명·주소에 맞춰 방문하도록 안내한다. 정확한 접수층은 예약확인서를 따른다.

## Slim Osaka B/C

슬림 공식 가이드는 Osaka 내 Shinsaibashi, Umeda, Tennoji와 Shinsaibashi 두 번째 지점(Atom Beauty Surgery Shinsaibashi)을 안내한다. Shin-saibashi booking도 실제로는 두 번째 지점이 될 수 있고, 정확한 주소는 예약 후 My Reservation에서 확인해야 한다. 따라서 현시점에 last-mile fee는 null. Namba↔Shinsaibashi ¥190 one way / ¥380 roundtrip은 후보 경로로만 남기고 scenario total에는 적용하지 않는다.

## 비용 분리 규칙

- `japanLocalTransport`: airport/port↔city hub.
- `localTransfer`: selected city hub/station↔clinic.
- walking 1~4분은 station-to-clinic paid fare가 없다는 뜻만 가진다; hotel-to-station fare를 0으로 만들지 않는다.
- Baba ¥1,120 and MIL ¥380 are hub-assumption route candidates, not actual hotel-to-clinic totals.
- 2027 date-specific transit schedules and reservation/stock/doctor approvals remain unverified.
- all finalPrice=null; actuallyBookable=unverified; complete total 0.

## Sources

- Baba MHLW: https://www.iryou.teikyouseido.mhlw.go.jp/znk-web/juminkanja/S2430/initialize?kikanCd=2400073260&kikanKbn=2&prefCd=40
- Nishitetsu 2026-04-01 fare change: https://www.nishitetsu.co.jp/ja/news/news20251224_1/main/0/link/25_094.pdf
- Kasuga Yayoi fares: https://www.city.kasuga.fukuoka.jp/miryoku/yayoi/1002693.html
- Kasuga Yayoi route 7: https://www.city.kasuga.fukuoka.jp/kurashi/douro/yayoi/1001364/1005211.html
- Kasuga Yayoi route 4: https://www.city.kasuga.fukuoka.jp/kurashi/douro/yayoi/1001364/1005208.html
- Lapis access: https://tenjin.lapis-clinic.com/ko/access/
- MIL access: https://mil-clinic.com/clinic/access
- Osaka Metro fare: https://subway.osakametro.co.jp/guide/fare/fare/price.php
- Slim branch guide: https://kr.slim-clinic.beauty/guide/
- AND Nagoya access: https://and-bg.com/medical-diet/access/nagoya/
- Meitetsu Centrair-Nagoya: https://trainbus.meitetsu.co.jp/meitetsu-transfer/

## Remaining

1. Actual hotel address and hotel-to-hub leg for all nine scenarios.
2. Exact-date 2027 public bus/train schedule and transfer waits.
3. Slim Osaka post-booking exact branch address.
4. Slim Nagoya booking page floor confirmation.