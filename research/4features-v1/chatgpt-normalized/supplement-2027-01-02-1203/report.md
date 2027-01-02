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
| BAO A 약값 | ¥98,400 | 기존 GPT PR #98의 공식 4펜가 ×3 산술환산, 이번 회차 미재검증 |
| 호텔 냉장배송 | ¥2,200 | 기존 GPT PR #98에서 확인, 이번 회차 미재검증; 클리닉 픽업과 택일 |
| 덴진 1박 숙박 후보 | ¥13,960–¥29,660 | JTB 표시 범위, 객실/인원/실예약가 미확인 |
| 서울 자택↔인천공항 | 미확인 | 자택 출발 정류장 기준 경로·요금 미검증 |
| 항공 필수 세금·수하물 추가비 | 미확인 | 체크아웃 미검증 |

환산 가능한 서로 다른 통화의 항목을 합쳐 확정 총액으로 만들지 않았다. A의 여행 총액은 `null`, B/C는 BAO가 7.5mg 초과 용량을 취급하지 않는다는 기존 공식 근거 때문에 `unpriced` 유지.

## 실행성 및 반대검증

이 왕복편은 3월 2일 19:35 도착, 3월 3일 11:30 출발이므로 0박으로 처리할 수 없다. BAO 공식 안내상 호텔 냉장배송은 결제 후 1–2영업일 내 발송, 클리닉 수령은 결제 후 LINE으로 날짜·시간을 조율한다. 따라서 호텔 배송을 미리 준비하는 방식은 조건부 후보지만, 실제 도착일·호텔 프런트 수령 동의·수령 후 온도관리는 확인되지 않았다. 클리닉 수령은 출국편 전 진료시간과 수령시간을 대조해야 하나, 해당 시간 슬롯은 확인되지 않았다.

일본 후생노동성은 외국인 여행객에게 일본 체류 중 필요한 양을 처방하고 귀국 후에는 본국 주치의 진료를 받도록 하는 것이 적절하다고 안내한다. 이는 법정 펜 수 상한을 정한 문구는 아니지만, BAO의 “최대 3개월분” 게시 문구가 이 여행에서 12펜 처방 승인을 보장하지 않는다는 제한 근거다.

## 출처

1. BAO CLINIC 공식 영문 진료·수령 안내: https://bao-clinic.com/mounjaro-lp/en/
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
