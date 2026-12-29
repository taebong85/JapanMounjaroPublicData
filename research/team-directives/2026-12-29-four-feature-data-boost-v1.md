# 4대 기능 데이터 보강 전용 지시서 v1.0

- 작성일: 2026-12-29 KST
- 회차 ID: 2026-12-29-4features-data-boost-01
- 실행 방식: 1회성 보강 회차. 반복 실행이 아니며 기존 정기조사 일정은 변경하지 않는다.
- 조사 기간: 2027-02-15 ~ 2027-03-03
- 출발·귀국: 대한민국 GMP/ICN/PUS ↔ 일본
- 기준 저장소: taebong85/JapanMounjaroPublicData
- 기준 main SHA: e3be136f9a78e72d9efa32b39d8593451c89623d
- 기준 manifest generatedAt: 2026-12-29T18:17:20+09:00
- 공통 원문 지침: research/team-directives/2026-12-26-final-research-team-instructions.md

본 문서는 기존 공통 지침의 추가 지시이며 대체하지 않는다. 세 팀은 각자 독립 조사하고 해당 팀 namespace만 append-only로 보존한다. 다른 팀 결과를 복사하지 않는다. main 직접 수정·병합, 앱 반영, APK 변경은 하지 않는다.

## 1. 최신 기준선과 데이터 진단

| 기능 | 현재 기준 | 현재 문제 |
|---|---:|---|
| F1 AI 조사 대조 | 5,291 observations / 221 distinct clinicId | sourceUrl 보유 241건, sourceUrl 누락 5,050건, checkedAt 누락 3,595건, priceBasis=none 4,024건 |
| F2 총비용 | 7,449 cost components / 657 scenarios / 220 distinct clinicId | verified 942건, unverified 6,507건, required 6,945건, high-priority required unverified 1,918건 |
| F2 팀 교차표 | 171행 | same numeric 50, different amount/scope 20, not comparable 38, both unpriced 57, quarantined 6 |
| F3 원정 실행 | 463 clinic scenarios / 31 transport corridors | pending 328, conditional 110, infeasible 23, arithmetic-feasible 2, actuallyBookable unverified 463/463 |
| F4 가격 단계 | 437 price-stage rows | advertisedPrice 존재 426건, checkoutPrice 0건, finalPrice 0건, actualExpense 0건, rankingEligible 0건 |

세부 진단:
- F1 기존 공통 시나리오 15개는 약값 숫자가 15/15 일치하지만, 완전 비교 가능한 총액은 0건이다. 15개 여행 교차표도 실제 예약 가능 상태는 전부 unverified다. 수치 일치와 동일한 패키지·수령·여행 조건 일치는 별도 판정한다.
- F1 sourceAgent 분포는 Pickle 5,232 / Muse 45 / GPT 14다. F1의 sourceUrl 보유 241건은 약 4.6%다. 관찰 건수만 늘리지 말고 공식 근거와 확인시각을 늘린다.
- F2의 high-priority + required + unverified 항목 1,918건을 먼저 해결한다. sourceUrl 누락 6,507건, checkedAt 누락 3,808건이다.
- F2 교차표에서 20건의 금액·범위 차이는 한쪽 값으로 자동 통일하지 않는다. 38건의 비교불가, 57건의 양쪽 미산출도 금액 충돌과 구분한다.
- F3 시나리오 463건은 실제 예약 가능 여부가 모두 unverified다. visitorEligibility는 unconfirmed 401, true 50, pending 9, verified_restricted 3이다. clinicHoursKnown은 false 318, true 130, null 15다.
- F3 코리도어 31건은 실제 예약 가능 여부가 모두 unverified다. 귀국편 출발시각 누락은 25건이다. 운임 유형은 listing_observed 17, historical 8, official_published_fare 3, official_promo 1, unavailable 1, unverified 1이다. 공식 운임 페이지가 존재한다는 것과 해당 날짜 실제 예약 가능은 다르다.
- F4 범주는 항공 31, 선박 7, 숙박 15, 병원 약값 201, 병원 수수료 160, 시나리오 총액 23건이다. 결제 전 단계 가격은 아직 확보되지 않았다. 일부 레코드의 live_verified 표시도 checkoutPrice 검증과 동일한 뜻이 아니다.
- F1 distinct clinicId 221건, F2 distinct clinicId 220건은 원본 식별자 수이며 canonical provider 수가 아니다. alias·지점·온라인 사업자 구분을 유지하고 중복 집계만 방지한다.

## 2. 이번 회차 목표와 완료 기준

목표는 작업량 기준이며, 확인되지 않은 값을 채우거나 상태를 승격해 달성하지 않는다.

| 기능 | 1회성 목표 | 완료 기준 |
|---|---|---|
| F1 | 기존 15개를 재검증하고 정확 일치하는 새 cross-team scenario pair 최소 15개 추가, 총 30개 이상 | canonical provider/지점, A/B/C, 용량·펜 수·기간·서비스·수령경로 일치. 새 관찰에 sourceUrl과 checkedAt 필수 |
| F2 | 상위 30개 병원 후보의 A/B/C 90개 시나리오 감사, high-priority 필수비용 gap 최소 60개 재확인 | 항목별 금액·통화·필수 여부·근거·checkedAt 기록. 필수 미확인은 null. 조건이 모두 확인된 경우만 complete |
| F3 | 우선 코리도어 10개 이상 왕복 전구간 재확인, 기존 31개 코리도어의 귀국시각 누락 해결 시도 | 출국·귀국 시간, 날짜별 운항, 실제 예약조회, 병원 영업·방문객·처방·재고·수령 조건 분리 |
| F4 | 가격 단계 확인 시도 40건: Pickle 병원 약값 10·진료/필수수수료 10, Muse 항공 10·선박 4·숙박 6. GPT는 별도 독립 교차검증 10건을 수행하며, 기존 대상의 감사일 수 있으므로 신규 stage row와 중복 집계하지 않는다. 총 50건의 확인 작업이다. | 결제 전 공개 화면의 checkoutPrice만 기록. 금액 미노출은 null과 사유 유지. 구매·예약·결제 금지 |

### 우선순위
1. P0: F2의 1,918개 고우선순위 필수 미확인 항목.
2. P0: F3 귀국편 시각, 날짜별 운항, 병원 영업시간과 예약 가능 확인.
3. P1: F1 동일 조건 교차쌍 및 근거 URL/확인시각 보강.
4. P1: F4 검색·게시 가격에서 결제 전 확인 가격 단계로 연결.
5. 미확인은 미확인으로 유지한다. 근거가 없는 complete, actuallyBookable, final price는 만들지 않는다.

## 3. 모든 팀 공통 규칙

### 3.1 독립성·보존
- Pickle은 Pickle namespace, Muse는 Muse namespace, GPT는 GPT/archive namespace만 작성한다.
- 다른 팀의 관찰값·가격·상태·출처·checkedAt를 복사해 독립 조사인 것처럼 기록하지 않는다.
- 기존 기록은 삭제·덮어쓰기하지 않는다. 변경은 새 이력으로 append-only 보존한다.
- 최신 main에서 팀별 브랜치를 만들고 별도 폴더와 namespace에 제출한다. main 직접 수정·병합하지 않는다.
- Gemini는 조사·비교·동기화 대상에서 제외한다.
- 과거 자료는 과거 스냅샷으로만 사용한다. 현재 상태로 쓰려면 공식 출처를 새로 확인한다.

### 3.2 증거·가격·개인정보
- 병원·운항사·선사·교통사업자·숙박업체 공식 직접 URL 우선. 예약 플랫폼·검색 결과는 2차/목록 증거로 구분한다.
- 실제 조회한 시각만 checkedAt으로 기록하고 시간대는 +09:00 사용.
- 용량, 판매 단위, 펜 수, 기간, 지점, 진료 방식, 수령경로, 세금 및 필수수수료를 분리 기록한다.
- 공식 패키지 가격과 단가 산술 환산, 혼합 용량 합산, 프로모션, 과거 가격, 검색 목록 가격, 결제 전 합계는 서로 다른 근거 등급으로 유지한다.
- 0원은 공식적으로 무료 또는 비용 미발생이 확인된 경우에만 기록한다. 미확인은 null/unverified.
- 처방 승인, 재고, 예약 가능, 외국인/비거주자 적격, 호텔 배송, 냉장 수령을 각각 독립 확인한다.
- 선택 증명서 비용은 기본 필수 최저가에 자동 포함하지 않는다. 필수 여부 충돌은 conflicting으로 유지한다.
- 로그인, 예약, 주문, 결제, 개인 정보 제출을 하지 않는다. 공개 또는 비결제 상태에서 확인 가능한 화면까지만 조회한다.
- 영수증 원본, 실제 개인 지출, 예약번호, 여권, 이메일, 전화번호 및 결제정보를 public data에 올리지 않는다. F4 actualExpense 공개건수는 0건을 유지한다.

### 3.3 공통 비교키
- 병원: canonicalProviderId + clinicId + branchId + scenarioCode(A/B/C) + dosePlan + pens + durationMonths + serviceType + pickupPath.
- A: 7.5mg 3개월·12펜. B: 10mg 3개월·12펜. C: 10mg 1개월(4펜) + 12.5mg 2개월(8펜).
- 여행: originCode + gatewayCode + outboundDate + returnDate + tripType + nights + transportMode + outboundSegment + returnSegment.
- 필수 비용: 약값, 초진/재진료, 병원 필수수수료, 배송/냉장배송/수령, 국제 왕복 이동, 한국 내 공항·항만 이동, 일본 현지 이동, 숙박, 세금·결제수수료.
- 필수 항목 하나라도 미확인이면 총액 complete 금지. 다른 날짜·지점·수령경로·진료 방식의 값을 섞지 않는다.
- arithmeticFeasible와 actuallyBookable은 분리한다. 운임 목록이나 산술만으로 실제 예약 가능을 true로 판정하지 않는다.
- 기존 필드명, 타입, 상태 어휘를 유지한다. enum을 임의로 새로 만들지 않는다.

### 3.4 제출 품질
- 팀별 보고서, JSON 원본, source inventory, 미확인·충돌 목록, manifest를 제출한다.
- JSON parse, recordCount, 중복 ID, canonical alias, 금액/통화/날짜 타입, sourceUrl, checkedAt, 각 split 1MiB 미만, SHA-256을 검사한다.
- 팀은 PR까지 제출하고, 총괄 승인 전 canonical data·앱 loader·main·APK를 변경하지 않는다.

## 4. Pickle 조사팀 지시 — F1/F2 병원 가격·필수비용

**역할:** 병원 공식 가격, 진료·필수수수료, 외국인·비거주자 정책, 배송·수령·냉장수령 비용의 독립 확인. 전체 여행 경로 feasibility는 Muse 영역이며, 과거 운임을 현재 운임으로 재사용하지 않는다.

### 대상 및 작업
1. 최신 F2 costComponents 중 priority=high, required=true, status=unverified인 1,918건을 작업 목록으로 정리한다.
2. 공식 약가 게시 여부, A/B/C 용량 범위, 지점별 취급, 방문객 정책, 원정 후보 도시 연계를 기준으로 병원 후보 상위 30개를 선정한다.
3. 해당 병원의 A/B/C 총 90개 시나리오를 감사한다. 미판매 용량·비공개 가격은 산술로 만들지 말고 미확인/비적용 규칙에 맞게 남긴다.
4. F2 high-priority 필수 gap 최소 60건을 실제 근거로 재확인한다.
5. 기존 F1 공통 15개와 겹치는 병원은 같은 clinic/branch/plan 기준으로 공식 페이지를 새로 확인한다. 기존 Muse/GPT 수치나 판정을 복사하지 않는다.
6. F1 새 관찰은 정확 일치하는 신규 비교쌍 최소 15개를 채우도록 선정한다. 동일 provider/branch, dose, pens, duration, serviceType, pickupPath를 확보한다.

### 세부 조사
- 7.5mg, 10mg, 12.5mg 각각의 1펜/4펜/12펜/공식 패키지 가격을 분리.
- 공식 12펜 패키지와 4펜 가격×3 환산을 구분. 혼합 C는 병원이 해당 조합을 공식 판매·게시한 경우만 공식 가격 처리.
- 초진·재진·진료료·처방료·필수 수수료·세금·배송·냉장배송·수령 수수료 각각 확인.
- 증명서/영문 처방전/진료명세서는 필수·선택·포함·발급불가·미확인·상충 구분.
- 외국 국적, 일본 비거주 단기 방문객, 온라인 진료의 일본 내 위치요건, 최대 처방 펜 수/기간, 의사 개별 결정, 요구 신분서류, 호텔·우체국·택배 영업소 수령, 냉장 운송을 개별 확인.
- 공식 페이지에 없는 재고·예약 슬롯은 추정하지 않는다. 실제 문의를 하지 않았다면 문의한 것처럼 쓰지 않는다.
- 확인할 수 없는 데이터는 미확인 사유와 조회 경로를 남긴다.

### 기존 데이터 구조
F1 observation: id, sourceAgent, clinicId, fieldName, dose, pens, durationMonths, serviceType, pickupPath, currency, priceBasis, value, evidenceStatus, evidenceType, sourceUrl, originalSourceUrl, checkedAt.
F2 cost component: id, sourceAgent, namespace, clinicId, scenarioId, scenarioCode, costType, originalCostType, amount, currency, required, status, verificationStatus, evidenceBasis, sourceUrl, originalSourceUrl, checkedAt, priority, note.

### 제출물
- research/4features-v1/pickle/data-boost-2026-12-29/ 아래 원본 JSON, sources, summary, 미확인·충돌 목록, manifest.
- Pickle namespace와 이력에 append-only 반영.
- 보고서에 신규 관찰/병원/시나리오/가격/수수료 확인 수, gap 확인 수, 완전 해결·부분 해결·미확인·상충 수, URL 및 checkedAt를 명시.
- 총괄 승인 전 complete 승격 또는 canonical main 반영 금지.

## 5. Muse 조사팀 지시 — F3 왕복 경로 및 F4 교통·숙박

**역할:** 날짜별 항공·선박 운항, 왕복 전체 구간, 예약조회 가능성, 숙박·현지 이동, 병원 방문 시간 연결을 독립 확인한다. Pickle fare listing을 현재 예약가처럼 복사하지 않는다.

### 대상 및 작업
1. 기존 31개 transport corridor를 전수 점검하고, 특히 귀국편 출발시각이 없는 25개를 우선한다.
2. 우선 검증 경로 10개 이상을 선정한다. 김포(GMP), 인천(ICN), 부산(PUS) 출발과 후쿠오카(FUK), 오사카(KIX), 나고야(NGO), 도쿄(HND/NRT), 쓰시마 등 기존 실제 후보를 대상으로 한다.
3. F4 이동·숙박 price-stage 20건을 선정한다. 목표 구성은 항공 10, 선박 4, 숙박 6건으로 하고, 결제 전 조회 화면까지 접근 가능한지 확인한다.
4. 조사 기간은 2027-02-15~2027-03-03. 당일치기와 1박은 같은 날짜·병원·교통편 조건으로 비교한다.

### 세부 조사
- 출국/귀국 각각 운항사·편명/선명·터미널/항만·출발/도착시각·날짜별 운항 여부·왕복 총액·필수 세금/수수료·수하물 포함 여부 확인.
- 출국편과 귀국편을 동일 여행의 왕복으로 연결. 귀국편 시간 또는 날짜가 확인되지 않으면 feasible/예약 가능 판정 금지.
- 공개 예약 페이지에서 실제 날짜·인원·왕복·수하물 조건을 선택해 좌석/객실 가능 여부와 결제 전 합계가 표시되는지 확인. 로그인·결제·예약 확정 금지.
- 항공사/선사 공식 시간표와 실제 예약 화면을 구분. 검색 플랫폼은 secondary/listing evidence로 기록.
- 공항/항만→도시, 도시→병원, 병원→수령 장소의 요금·소요시간·환승을 분리. 편도요금을 왕복으로 자동 처리하지 않는다.
- 0박의 숙박비는 0원 확정. 1박 이상은 확인가격/추정/null을 구분한다. 호텔 냉장보관과 의약품 수령 동의를 추론하지 않는다.
- 병원 영업시간·예약·비거주자 적격·처방·재고·수령은 별도 근거로 연결한다. 단순 산술만으로 feasible 판정 금지.
- F4 checkoutPrice를 확인할 수 없으면 null과 이유를 기록한다. 실제 구매 없이 finalPrice를 생성하지 않는다.

### 기존 데이터 구조
F3 clinic scenario: id, sourceAgent, namespace, recordType, clinicId, clinicName, scenarioId, tripType, transportMode, corridorId, verdict, arithmeticFeasible, actuallyBookable, visitorEligibility, clinicHoursKnown, clinicHoursText, segments, blockers, assumptions, checkedAt, sourceUrl, notes.
F3 corridor: id, sourceAgent, namespace, recordType, corridorId, sourceScenarioId, origin, originCode, destinationGateway, gatewayCode, clinicCities, transportMode, tripType, nights, carrier, outboundDate, returnDate, outboundSegment, localTransitSegment, returnSegment, fareType, arithmeticFeasible, actuallyBookable, verdict, blockers, assumptions, checkedAt, sourceUrl, note.
F4 price stage: id, sourceAgent, namespace, clinicId, scenarioId, category, productOrService, provider, priceBasis, currency, advertisedPrice, checkoutPrice, finalPrice, actualExpense, stage, stageStatus, verificationStatus, sourceUrl, originalSourceUrl, bookingPageUrl, checkedAt, relatedId, taxIncluded, mandatoryFees, baggageIncluded, notes, rankingEligible.

### 제출물
- research/4features-v1/muse/data-boost-2026-12-29/ 아래 corridor, clinic scenario, price-stage, route-source inventory, summary, blockers, manifest.
- Muse namespace 및 이력에 append-only 반영.
- 왕복시각 완성 경로, 예약조회 결과, 운항없음/미확인, 병원 방문시간 충족, 이동·숙박 가격단계를 구분해 보고.
- actualExpense는 공개 제출하지 않는다. 구매 완료 없는 finalPrice 추정 금지.

## 6. GPT 독립 조사팀 지시 — 공식 근거·교차검증·정규화

**역할:** Pickle·Muse와 별개로 독립 조사하고 공식 출처를 검증한다. GPT는 데이터 품질 및 충돌 분석을 담당한다. Pickle/Muse 최종 채택, canonical main 통합, 앱 반영 및 APK 빌드는 총괄 승인 없이 수행하지 않는다.

### 대상 및 작업
1. 현재 F1 normalized crosswalk 15개를 지점·A/B/C·가격유형·확인시각 기준으로 공식 페이지에서 독립 재확인한다.
2. F2 crosswalk 중 different amount/scope 20건, not comparable 38건, both unpriced 57건을 분류한다. 우선순위 상위 20건을 공식 출처로 독립 재검증한다.
3. F3 normalized trip comparison 15건의 날짜/귀국편 불일치, 배송 목적지 미확인, 지점 위치 불일치를 독립 검증한다. 코리도어 최소 10개에 대해 공식 운항/예약 출처의 왕복 시간을 확인한다.
4. F4 병원 약값/수수료/교통가격 10건을 선정해 Pickle/Muse 조사 대상과 중복을 최소화하고 독립 확인한다. 비결제 상태에서 checkoutPrice가 보이면 기록한다.
5. main에 현재 들어간 GPT F1 observations 14건, F2 cost components 90건, F3 scenarios 12건, F4 price stages 8건도 URL·근거·checkedAt의 최신성/공식성 관점에서 새로 검증한다. main에 있다는 이유로 기존 결과를 독립 증거로 재사용하지 않는다.

### 세부 조사
- 공식 병원·운항사·선사·교통사업자 원문을 직접 확인한다. 타 팀 레코드 값은 복사하지 않는다.
- 가격 게시일·적용일·조회일·지점·판매 단위·세금·수령 경로·방문객 적격성을 분리 검증한다.
- F1에서 exact-key match만 comparable로 처리한다. 숫자 일치와 공식 패키지·서비스·여행·실제 지출 일치를 혼동하지 않는다.
- F2 금액 차이는 용량/펜 수/기간, 공식 패키지 vs derived, 세금·진료 포함 범위, alias/지점, 배송·수령 경로, 조회시점, 언어별 공식 페이지 차이로 원인을 분류한다.
- F3는 출국·귀국 전 구간 및 병원 진료·수령 시간까지 검증한다. 실제 예약 가능이 확인되지 않으면 unverified.
- F4는 advertised/listing, official published, checkout, final, actual 단계를 분리한다. 주문 또는 개인 정보 제출 없이 확인 가능한 단계까지만 기록한다.
- 증거가 부족하면 unverified/conflicting/not_comparable/pending을 유지한다. 상충값을 자동 채택하지 않는다.

### 제출물
- GPT 독립 결과는 archive.chatgpt 및 GPT 전용 보고서에 append-only 보존.
- research/team-reports/chatgpt/2026-12-29-four-feature-data-boost-audit.md 작성.
- 필요 시 research/4features-v1/chatgpt-normalized/ 아래 날짜 버전 crosswalk를 신규 생성. 기존 파일 덮어쓰기 금지.
- 모든 신규 기록에 sourceAgent=chatgpt, sourceUrl, originalSourceUrl, checkedAt, 근거등급, 비교범위, blocker를 기재.
- 최신 main 기준 별도 branch/PR 제출. Pickle/Muse namespace와 canonical data는 수정하지 않는다.

## 7. 총괄 통합 승인 게이트

세 팀 PR이 모두 도착한 이후 총괄이 아래를 수행한다.
1. 각 PR의 분기 기준 main SHA와 namespace 보존 확인.
2. F1 canonical provider/branch와 A/B/C exact-key match 재계산. 숫자 일치만으로 comparable 승인 금지.
3. F2 상위 30개 병원의 A/B/C 비용표 비교. 필수 미확인 하나라도 있으면 complete 금지.
4. F3 귀국편 시각·날짜별 운항·예약조회·병원 영업·방문객 적격·처방/재고/수령을 분리 검증.
5. F4 게시가·checkout·final의 의미, 통화, 필수 추가비용을 점검. 개인 실제 지출은 public data에서 제외.
6. 팀간 충돌은 source URL·확인시각·적용 범위를 나란히 보존하고 자동 덮어쓰기 금지.
7. canonical data 반영과 loader/schema/test 변경은 별도 총괄 승인 후 수행. APK 빌드·실기기 테스트는 그 다음 단계로 분리.

## 8. 완료 보고 양식

각 팀은 회차 ID, 팀명, 실제 조사시작/종료시각(KST), 기준 main SHA, 신규 관찰 수, 중복/alias 수, 고유 병원·지점·시나리오 수, F1 URL·checkedAt·exact-key pair 수, F2 필수비용 확인·미확인·상충·비적용 수, F3 왕복시각·예약조회·영업/방문객/처방/재고/수령 결과, F4 advertised/checkout/final 관찰 수, actualExpense 공개건수(0), source inventory, 개인정보 검사, JSON parse, recordCount, SHA-256, split size, PR URL/번호/head SHA, CI 결과 및 미해결 blocker를 보고한다.

**금지사항:** 미확인을 0으로 대체, 과거 운임 carry-forward를 현재가로 표기, 목록 가격을 confirmed booking으로 표기, 처방·재고·외국인 적격 추정, 실제 개인 지출 공개, 타 팀 namespace 덮어쓰기, main 직접 수정·병합, 앱/APK 반영.
