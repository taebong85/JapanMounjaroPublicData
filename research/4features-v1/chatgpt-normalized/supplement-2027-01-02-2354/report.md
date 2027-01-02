# GPT F2 후속 — BAO CLINIC 후쿠오카 이동비용 일부 확인

- surveyDate: 2027-01-02
- checkedAt: 2027-01-02T23:54:23+09:00
- sourceAgent: chatgpt
- sourceRun: gpt-automation-2027-01-02T23:54:23+09:00
- taskId: GPT-F2-20270102-BAO-TRANSIT-FOLLOWUP
- baseMainSha: `c3f211256bcd4e1ff9f364e90c46bdeff2dc9f73`
- work unit: F2, BAO CLINIC Fukuoka Hakata, A/B/C
- task status: `partial`

## 이번 회차에서 확인한 내용

1. AREX 일반열차 공식 운임표에서 서울역↔인천공항 T1 성인 교통카드 편도 ₩4,750, T2 편도 ₩5,350을 확인했다. 왕복 산술은 T1 ₩9,500, T2 ₩10,700이다. 이는 서울역 기준이며 서울 자택↔서울역 이동비는 포함하지 않는다. 항공편 터미널도 별도 확인해야 한다.
2. 후쿠오카시 지하철 공식 요금표는 3km 초과~7km 구간 성인 편도 ¥260이다. 후쿠오카공항역↔덴진역 경로 5.8km 확인을 결합하면 왕복 ¥520이다. 호텔↔클리닉 구간은 포함하지 않는다.
3. BAO 공식 한국어 방문객 페이지를 재확인했다. 7.5mg 4펜 ¥32,800, 7.5mg 초과 용량 미취급, 최대 3개월/12펜은 의사 판단 상한이며 희망량보다 적게 처방될 수 있다. 호텔 프런트 냉장배송 ¥2,200, 후쿠오카 하카타 지점 직접수령은 2027-01-04부터 배송비 없음, 영문 처방증명서·진료비 포함/무료, 보냉백 무료, 아이스팩 선택 ¥400이다. 페이지의 일반 재고 표시는 특정 용량 12펜 예약재고를 입증하지 않는다.
4. 후생노동성 2026-12-08 장관 회견은 외국인 여행객에게 일본 체류 중 필요한 양을 처방하고 귀국 후 본국 주치의 진료를 받도록 하는 것이 적절하다고 설명한다. 이는 수치로 된 법정 펜 상한은 아니지만, 2일 여행에서 3개월분을 당연시할 수 없다는 의료안전 제한 근거다.

## 비용 반영

- 서울역↔ICN T1 왕복: ₩9,500 (derived from official one-way fares)
- 서울역↔ICN T2 왕복: ₩10,700 (derived from official one-way fares)
- Fukuoka Airport↔Tenjin 왕복: ¥520 (derived from official fare band and route distance)

이 금액들은 전체 여행 총액이 아니다. 서울 자택↔서울역, 날짜별 왕복 항공 최종결제액·필수 수하물/세금, 숙박·호텔 수령 동의, 의사 승인·12펜 용량별 재고가 남아 있다.

## A/B/C 판정

- A: `partial`. 7.5mg 공식 4펜 단가에서 12펜 ¥98,400은 산술환산일 뿐 공식 12펜 패키지가 아니다. 의사 승인·실제 재고 미확인.
- B: `unpriced`. 10mg은 BAO 공식 페이지에서 미취급.
- C: `unpriced`. 10mg 및 12.5mg 미취급, 공식 혼합가격 없음.

## 미완료 및 다음 작업

`GPT-F2-20270102-BAO-TRANSIT-FOLLOWUP`은 partial로 유지한다. 다음 작업은 동일한 2027-03-02~03 날짜의 ICN↔FUK 왕복 예약단계·최종 결제 전 가격/수하물/세금과 서울 자택↔서울역을 확인하고, 호텔 1박/냉장수령 동의를 별도 검증하는 것이다. 결제나 예약 제출은 하지 않는다.

## Sources

- https://www.airportrailroad.com/train/normal/fare
- https://subway.city.fukuoka.lg.jp/fare/futuken/?lan=en
- https://bao-clinic.com/mounjaro-lp/ko/
- https://www.mhlw.go.jp/stf/kaiken/daijin/0000194708_01002.html
- https://transit.yahoo.co.jp/search/result?all=1&d=02&expkind=1&from=福岡空港(鉄道)&to=天神&type=1&ws=3&y=2027

No Pickle/Muse namespace, canonical data, PublicData main, App/UI/loader/APK changes. No personal or payment information collected.
