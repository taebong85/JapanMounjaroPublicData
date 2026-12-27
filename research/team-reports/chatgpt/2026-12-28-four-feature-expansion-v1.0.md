# GPT 독립 조사팀 — 4대 기능 확장 v1.0 최초 1회 조사

- 조사 기준: 2026-12-28 08:09:00 +09:00
- 조사 기간: 2027-02-15 ~ 2027-03-03
- 역할: 독립 공식 출처 재검증, 데이터 구조·산식 검증, GPT namespace 기록
- 범위 제한: 218개 병원 레코드 구조 감사 + 공식 출처 표본 재검증. 218개 전부를 실시간 공식 페이지로 재확인한 것은 아님.

## 기준 데이터

- clinics 218 (고유 ID 218), routes 73, transportDeals 38, travelScenarios 42
- 약값 일부 존재 187, main 비교 대상 116, unpriced clinic records 102
- 공식 가격 근거 47, secondary only 140, no price 31
- 완전 검증 총비용 0

## 218개 병원 필드 격차

| 필드 | 존재 | 누락 |
|---|---:|---:|
| 가격 객체 | 218 | 0 |
| 초진/진찰료 | 139 | 79 |
| 예약 상세 | 26 | 192 |
| 영업시간 | 146 | 72 |
| 배송 | 28 | 190 |
| 교통 시간표 | 26 | 192 |
| 숙박 옵션 | 26 | 192 |
| 비용 구성 | 216 | 2 |
| 가격 출처 | 217 | 1 |
| sourceUrl/sourceUrls | 200 | 18 |

필드 존재는 확인 완료를 의미하지 않는다. 가격 필드도 공식/2차·4펜/12펜·패키지/환산을 따로 판정해야 한다.

## 기능 1 — AI 조사 결과 대조 센터

현재 GPT 독립 병원 검증 이력은 62건이나 218개 전체에 대한 동일 키의 3팀 비교 데이터셋은 없다. 권장 관찰 키: clinicId + fieldName + scenarioKey + dose + pens + durationMonths + sourceAgent + checkedAt. 결과 판정은 같은 단위·조건·시간 범위가 일치할 때만 consistent/conflicting/single_source/unverified/not_checked로 계산한다.

## 기능 2 — 총비용 미확인 항목 해결 센터

현재 complete 0, partial 가격 대상 116, unpriced 102. 초진료 누락 79, 배송 누락 190, 예약·시간표 상세 누락 192, 숙박 옵션 누락 192. 필수 항목 하나라도 미확인/추정이면 partial, 병원 약값 자체가 없으면 unpriced. 증명서는 mandatory/optional/included/unavailable/unknown/conflicting을 별도 관리하고 optional은 기본 최저가에서 제외.

## 기능 3 — 일본 원정 실행 가능성 자동 판정

기존 routes 73, transportDeals 38 (항공 31, 선박 7), travelScenarios 42. 운임 유형은 unverified 17, historical 9, promo_advertised 7, live_verified 5. 여기서 live_verified는 게시 운임/시간표 근거이며 최종 결제 확인이 아니다. 병원 영업·실제 예약 슬롯·입국수속·공항/항만↔병원 이동·귀국 마감 버퍼가 모두 검증되지 않아 확정 feasible 판정 불가. 기존 시나리오의 dayTripFeasible 표시를 실제 예약 가능으로 승격하지 않는다.

## 기능 4 — 공개 가격과 실제 결제 가격 검증

현재 실제 결제/checkout 확인된 transport deal 0. 검색 목록은 listing_observed, 공식 프로모션은 promo_advertised, 게시 운임은 official_published_fare, 최종 결제 미확인 시 finalPrice=null. 로그인·예약·결제는 수행하지 않는다. 실제 결제 입력은 앱 로컬 전용이며 공개 저장소·조사팀 자료로 수집하지 않는다.

## 독립 공식 출처 재검증 — LPC 라피스 텐진

공식 페이지: https://tenjin.lapis-clinic.com/aesthetic/medical-weight-loss/

- 7.5mg 4펜 ¥27,000, 10mg 4펜 ¥33,000 (세금 포함)
- 해외 거주자 초진료 ¥4,000, 재진료 ¥0
- A 12펜 비교 산술: ¥27,000×3 + ¥4,000 = ¥85,000 (공식 12펜 패키지가 아님)
- B 12펜 비교 산술: ¥33,000×3 + ¥4,000 = ¥103,000 (공식 12펜 패키지가 아님)
- C: 12.5mg 가격/혼합 패키지 미게시, unpriced
- 용량·수량은 의사 판단, 재고에 따라 희망 용량/수량 미처방 가능
- 이전 A ¥88,000/B ¥106,000은 증명서 ¥3,000을 포함한 기준. 현재 공식 가격표에 증명서 비용이 없으므로 가격 인하가 아닌 증명서 포함 기준 충돌로 보존.

## 추가 공식 판정 기준

- MHLW 온라인 진료 환자 안내: 의사가 처방을 거절하거나 대면 진료로 전환할 수 있고, 신분증 확인과 약 수령 방식은 의료기관/약국별 확인이 필요. 이 페이지 자체는 모든 기관에 적용되는 일본 국내 물리적 위치 요건을 확정하지 않음. https://www.mhlw.go.jp/stf/newpage_38226.html
- Peach 수하물 정책: Minimum 위탁수하물 유료, Standard/Standard Plus는 1개 포함, 추가 수하물 유료. 노선·구매 채널별 비용 차이. https://cs.flypeach.com/hc/ja/articles/4659210434846-%E9%A0%90%E3%81%91%E6%89%8B%E8%8D%B7%E7%89%A9-%E5%8F%97%E8%A8%97%E6%89%8B%E8%8D%B7%E7%89%A9-%E3%81%AE%E6%96%99%E9%87%91%E3%81%AB%E3%81%A4%E3%81%84%E3%81%A6%E6%95%99%E3%81%88%E3%81%A6%E3%81%8F%E3%81%A0%E3%81%95%E3%81%84

## 제출 및 검증

- GPT namespace: archive.chatgpt part-07 append
- researchHistory +1, sourceHistory +3, featureSupportSnapshots +1
- priceHistory / changeEvents: 추가 0 (동일 조건의 실제 가격 변경으로 입증되지 않음)
- 개인정보·예약정보·영수증·실결제정보: 추가 0
- JSON parse: archive object JSON 생성·파싱 확인
- part-07 bytes: 18042
- part-07 SHA-256: 2df594caefdaa4643c7ce9ce49463b157194d2bc52a4848483a7e3940c711c71
- 기존 part-01~06 totalParts=7로 메타 갱신
- manifest fileCount/totalBytes/history counters 갱신
- 앱 코드/loader/APK/main: 변경 없음

## 미완료

1. 218개 병원 각각의 공식 페이지·방일 단기 방문객 처방 가능 여부·재고·예약 슬롯 실시간 재검증
2. A/B/C 4펜·12펜 공식 가격과 처방량 검증
3. 공항/항만·병원별 구간 시간표 및 입국/귀국 버퍼 전수 확인
4. 0박/1박 실제 예약 운임·숙박 결제 단계 미확인 항목 해결
5. 총괄 승인 후 schema 채택 및 앱 반영 여부 결정

총괄 승인·채택 전에는 제안 스키마를 앱 필수 필드로 만들지 않는다.
