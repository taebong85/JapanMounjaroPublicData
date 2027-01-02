# GPT F2 비용 보완 — BAO CLINIC 후쿠오카 왕복·현지 이동·1박 비용

- surveyDate: 2027-01-02
- checkedAt: 2027-01-02T12:03:43+09:00
- taskId: `GPT-F2-20270102-BAO-FUKUOKA-TRAVEL-COSTS`
- baseMainSha: `aeec063e55834420f4be351885e7b26bd1203df8`
- sourceAgent: `chatgpt`
- 작업 범위: 기존 F2 BAO CLINIC 1곳의 미완료 여행 필수비용 보완. 신규 병원 발굴이나 F1/F3/F4 전수 수행 아님.
- 상태: `partial`

## 확인한 여행 조건

- 1인, 일반석, 인천(ICN)↔후쿠오카(FUK), 2027-03-02 출국 / 2027-03-03 귀국.
- Trip.com 실시간 검색 결과 최저 표시 왕복가: **₩255,100**, 이스타항공 ZE649/ZE646 직항.
- 출국: 3/2 18:15 ICN T1 → 19:35 FUK 국제선 터미널, 80분.
- 귀국: 3/3 11:30 FUK 국제선 터미널 → 12:50 ICN T1, 80분.
- 출국편 검색 요약에는 위탁수하물 미포함, 귀국편에는 포함으로 표시되어 수하물 조건이 비대칭이다. 최종 결제 화면의 세금·수하물·취소 규정은 확인하지 않았다.

## 비용 확인

| 항목 | 확인값 | 판정 |
|---|---:|---|
| 국제 왕복 항공 | ₩255,100 | 실시간 검색 표시가, 체크아웃 최종액 아님 |
| 후쿠오카 공항↔덴진 지하철 | ¥520 왕복 | 공식 편도 ¥260 × 2 산술환산 |
| BAO A 약값 | ¥98,400 | BAO 공식 7.5mg 4펜 ¥32,800 재확인 ×3 산술환산; 공식 12펜 패키지 아님 |
| 호텔 냉장배송 | ¥2,200 | BAO 공식 고정요금 재확인; 호텔 프런트 수령 동의 필요, 클리닉 픽업과 택일 |
| 덴진 1박 숙박 후보 | ¥13,960–¥29,660 | JTB 표시 범위, 객실/인원/실예약가 미확인 |
| 선택 냉장 아이스팩 | ¥400 | BAO 공식 선택 추가품; 기본 필수 합계 제외 |
| 서울 자택↔인천공항 | 미확인 | 자택 출발 정류장 기준 경로·요금 미검증 |
| 항공 필수 세금·수하물 추가비 | 미확인 | 체크아웃 미검증 |

환산 가능한 서로 다른 통화의 항목을 합쳐 확정 총액으로 만들지 않았다. A의 여행 총액은 `null`, B/C는 BAO가 7.5mg 초과 용량을 취급하지 않는다는 기존 공식 근거 때문에 `unpriced` 유지.

## 실행성 및 반대검증

이 왕복편은 3월 2일 19:35 도착, 3월 3일 11:30 출발이므로 0박으로 처리할 수 없다. BAO 공식 영문 페이지(최종 업데이트 2026-12-25)는 7.5mg 4펜 ¥32,800, 냉장배송 ¥2,200, 무료 보냉백, 선택 아이스팩 ¥400을 게시한다. 온라인 진료는 해외에서 받을 수 있지만 의사가 체류기간·건강상태를 바탕으로 용량과 펜 수를 결정하며 최대 3개월분도 요청량보다 적을 수 있다. 호텔 배송은 호텔 프런트로만 가능하고, 숙소의 사전 동의가 필요하며 체크인일 이후 날짜로 지정해야 한다. 원하는 수령일 최소 1주 전 예약을 권장하고 결제 후 1–2영업일 내 발송하나, 배송 시간대는 보장되지 않는다. 클리닉 픽업은 2027-01-04부터 후쿠오카 하카타 지점에서 가능하고 결제 후 LINE으로 날짜·시간을 조율하며 여권을 제시해야 한다. 이 일정은 3/2 저녁 도착이므로 호텔 수령 동의 및 실제 도착 시각이 확인되지 않는 한 수령을 확정할 수 없다.

일본 후생노동성 2026-12-08 장관 회견은 외국인 여행객에게는 일본 체류 중 필요한 양을 처방하고 귀국 후 본국 주치의 진료를 받는 것이 적절하다고 설명한다. 이는 법정 펜 수 상한이 아니라 의료안전상 지침이다. BAO의 최대 3개월 문구도 환자별 의사 판단에 따른 상한일 뿐, 1박 방문에서 12펜 처방을 보장하지 않는다.

## 출처

1. BAO CLINIC 공식 영문 진료·수령·가격 안내(최종 업데이트 2026-12-25): https://bao-clinic.com/mounjaro-lp/en/
2. BAO CLINIC 공식 한국어 가격·수령 안내: https://bao-clinic.com/mounjaro-lp/ko/
3. 후쿠오카시 지하철 공식 운임표: https://subway.city.fukuoka.lg.jp/fare/futuken/?lan=en
4. JTB 호텔 마이스테이즈 후쿠오카 덴진 날짜별 요금표: https://www.jtb.co.jp/kokunai-hotel/htl/8115A77/?area=4013007&dateunspecified=1&multiarea=4013007&room=1&roomassign=m1&staynight=1&suggestkeyword=%E5%A4%A9%E7%A5%9E%E3%83%BB%E5%A4%A7%E5%90%8D&tycode=family_p
5. 일본 후생노동성 2026-12-08 장관 회견: https://www.mhlw.go.jp/stf/kaiken/daijin/0000194708_01002.html
6. Trip.com 실시간 왕복 검색(1인, 2027-03-02~03): https://kr.trip.com/flights/showfarefirst?dcity=SEL&acity=FUK&ddate=2027-03-02&class=Y&triptype=RT&quantity=1&childqty=0&babyqty=0&topflightno=ZE649%2CZE646&rdate=2027-03-03&sort=price&locale=ko-KR&curr=KRW&from=chatgpt&allianceid=8006699&sid=302809151&ouid=v1%2FpLEeWEwIAjgDgIhtle4pH7s1wxH0LjX9B4Tbro32SKTYYFZwtbEgYz

## 다음 작업

1. BAO 동일 조건의 서울 자택↔인천공항 대중교통 경로와 정확한 비용 검증.
2. 항공사/Trip.com 체크아웃 직전 운임·세금·수하물 조건을 재확인(결제 시도 없이).
3. 호텔 1박의 동일 인원·객실 조건 실예약 가능가 및 프런트 냉장수령 동의 확인.
4. 그 후에도 필수비용 누락이 남으면 `partial` 유지.

이번 제출은 GPT 전용 supplement이며, Pickle/Muse namespace, canonical data, PublicData main, App 코드/UI/loader/APK를 수정하지 않았다. main 병합이나 앱 반영을 수행하지 않는다.
