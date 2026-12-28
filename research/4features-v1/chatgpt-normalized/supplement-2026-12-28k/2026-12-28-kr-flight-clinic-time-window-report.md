# GPT 조사팀 — 한국시장 실시간 왕복 운임 및 2027-03-03 병원 진료시간 교차검증

- 확인 시각: 2026-12-28T13:27:00+09:00
- 기준 main: 7219734e21d0f8b7f8ac88c0b70a671d478f5066
- 공통 지침 blob: cf0437b4f6a78f62180db77e7bbe8b2884ecdcaf
- Trip.com search site: kr.trip.com / locale ko-KR / 1 adult / economy / ICN↔FUK and ICN↔NGO / 2027-03-03.
- 상태: search inventory only, no login, reservation or payment.

## 1. Trip.com 한국시장 실시간 검색

| 도착 | 왕복 조합 | 왕복 검색가 | 위탁수하물 표시 |
|---|---|---:|---|
| FUK | Jeju 7C1401 06:30–07:55 + Jeju 7C1404 13:00–14:30 | ₩292,200 | 포함 표시, kg 미표시 |
| FUK | T'way TW205 14:45–16:20 + TW208 20:20–22:05 | ₩306,550 | 포함 표시, kg 미표시 |
| FUK | Jin Air LJ421 06:55–08:15 + Jeju 7C1404 13:00–14:30 | ₩309,800 | 각 편 포함 표시, Trip.com은 별도 발권 결합상품 표시 |
| NGO | Jin Air LJ289 07:30–09:30 + LJ294 18:30–20:55 | ₩268,300 | 포함 표시, kg 미표시 |
| NGO | Jin Air LJ289 07:30–09:30 + LJ292 20:00–22:15 | ₩268,300 | 포함 표시, kg 미표시 |
| NGO | T'way TW341 08:00–09:55 + Jin Air LJ294 18:30–20:55 | ₩310,000 | outbound T'way 위탁 미포함, inbound Jin Air 포함; 별도 발권 결합상품 |

### 이전 관측값과 대조

- FUK Pickle 4F4-0038 ₩293,500 대비 이번 ₩292,200은 표시값 기준 -₩1,300. 단, 과거 레코드에 귀국편이 없어 같은 왕복 조합의 가격 변화라고 확정하지 않는다.
- NGO Pickle 4F4-0009 ₩249,200 대비 이번 LJ289/LJ294 및 LJ289/LJ292 ₩268,300은 +₩19,100. 과거 귀국편 미기재이므로 같은 왕복 조합의 가격 변화는 아니다.
- 검색 결과에서 위탁수하물 포함 여부만 확인되었고 허용 kg은 제공되지 않았다. 항공사 policy/certain fare family를 이 결과에 그대로 접목하지 말고 `checkedBaggageKg=null` 유지.

## 2. 2027-03-03 수요일 병원 운영시간

### Baba TotalCare (Kasuga)

- 공식 주간 진료시간: 수요일 09:00–13:00. 수요일 오후 휴진. 오전/오후 모두 종료 30분 전 접수 마감이므로 수요일 최종 접수 12:30.
- MHLW access: Kasugabaru Station에서 Yayoi community bus로 Hoshimigaoka 정류장, 도보 1분. 별도 Nishitetsu bus route도 있음.
- FUK Jeju return 13:00와 매우 촉박. 07:55 도착 후 입국·도심/가스가 이동·상담·처방·수령을 마치고 체크인 마감 전 공항으로 복귀해야 한다. 정확한 2027년 버스·철도 연결 및 진료 소요가 미확인이라 `tight_conditional_unverified` 유지.

### Lapis Clinic Tenjin

- 공식 평일 운영: 18:00–22:00, 최종 접수 21:30. 3/3 수요일은 평일.
- 메디컬 다이어트는 LINE 예약 전용, 당일/전날도 예약 접수 가능. 처방 여부·용량·수량은 현장 의사가 결정. 접수에서 약 수령까지 약 15분이라는 안내는 기준치이며 혼잡 시 변동.
- 13:00 귀국 Jeju 7C1404는 클리닉 개원 전 출발하므로 당일 진료 불가.
- T'way TW205/TW208는 16:20 FUK 도착, 20:20 귀국이어서 이론상 후보. 다만 Airport Express 2026 weekday timetable 기준 FUK international→Tenjin 16:44→17:24 또는 17:44→18:24. 두 번째는 클리닉 개원 후 도착이며, 귀국편을 위해 돌아올 때는 17:58 이후 공항행 express가 없어 domestic terminal shuttle + subway 등 다른 노선을 써야 한다. 정확한 March 2027 timetable/airport check-in buffer/LINE appointment availability를 확인하지 않아 `very_tight_unverified`.

### Slim Clinic Nagoya / AND Beauty Nagoya

- AND Beauty official clinic page: 10:00–20:00, nearest Nagoya Station or Kokusai Center, about 4-minute walk.
- Slim Clinic official booking guide: only reservation, selectable 10:00–18:00 every 30 minutes depending on branch/date; walk-in not appropriate. Arrive 10–15 minutes early; check-in/consultation/dispensing about 30–60 minutes.
- LJ289 arrives NGO 09:30. Meitetsu's normal ¥980 train sample takes about 36 minutes; μ-Sky can take 28 minutes but needs extra ¥450 μ Ticket (¥1,430 one way). Airport station is 5-minute walk from arrival lobby. A reserved 10:30–14:30 appointment window is schedule-plausible, followed by a return trip reaching the airport well before LJ294 18:30 or LJ292 20:00; actual exact date availability/doctor/stock remain unconfirmed.

## 3. 정규화 규칙

- Keep all six route options as independent Trip.com Korea market search observations; do not select one as a certified lowest total cost.
- `hasCheckedBaggage=true` only; `checkedBaggageKg=null` because the search result contains no kilograms.
- Separately-ticketed/mixed carrier options retain this condition; don't infer through-check of baggage or protected connection.
- Previous Pickle displayed-price difference is not a confirmed fare change if the historical return leg was not identified.
- Clinic opening hours are not appointment confirmations. Keep exact 2027-03-03 slots unverified; doctor decision and stock unverified.
- finalPrice null; actuallyBookable unverified; complete trip totals 0; no ranking.

## 4. Sources

- Baba official clinic and hours: https://baba-totalcareclinic.com/
- Baba MHLW access: https://www.iryou.teikyouseido.mhlw.go.jp/znk-web/juminkanja/S2430/initialize?kikanCd=2400073260&kikanKbn=2&prefCd=40
- Lapis official hours/LINE booking/visit procedure: https://tenjin.lapis-clinic.com/ko/
- Slim Clinic official reservation guide: https://kr.slim-clinic.beauty/guide/
- AND Beauty Nagoya official access/hours: https://and-bg.com/medical-diet/access/nagoya/
- Nishitetsu Airport Express fare/routes: https://www.nishitetsu.jp/bus/rosen/airportexpress/
- Nishitetsu weekday timetable, amended 2026-10-25: https://www.nishitetsu.co.jp/bus/rosen/airportexpress/
- Fukuoka Airport free shuttle/subway access: https://www.fukuoka-airport.jp/en/access/subway.html and https://www.fukuoka-airport.jp/en/flight/transit/
- Meitetsu Centrair access: https://www.meitetsu.co.jp/exp-nagoya/eng/1270186_8916.html
- Centrair Jin Air counter page: https://www.centrair.jp/en/flight/airline/1283454_2039.html

## 5. Outstanding checks

1. Actual appointment availability for all three providers on 2027-03-03.
2. Baba exact FUK airport↔Kasuga public transport path and visit duration on Wednesday morning.
3. Lapis T'way airport-to-clinic and clinic-to-airport transit on exact date, and the exact return-flight check-in deadline.
4. Slim Nagoya appointment slot and exact date train timetable / stock / doctor decision.
5. Trip.com fare detail for included baggage kg and final payment total.