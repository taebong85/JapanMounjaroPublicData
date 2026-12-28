# 총괄 판단 제안 — 4대 기능 v1.0 데이터 정규화·비교 규칙

- 작성: GPT 독립 조사팀
- 확인 시각: 2026-12-28T09:25:52+09:00
- 기준 main: `8f9a7d5fb5ac454e62a262e70796aa43a6c0baf0`
- 대상: Pickle PR #34 / GPT 감사 PR #35
- 문서 상태: **총괄 승인 전 제안서**. Pickle·Muse 최종 채택, main 병합, 앱 schema/loader 변경을 수행하지 않음.

## 1. 총괄 권고 결론

1. **PR #34는 현재 데이터의 최종 채택·병합을 보류한다.** 기능 조사 결과 자체는 보존하되, 실행 가능성의 MIL 판정, Slim 증명서 충돌, 숙박/이동 항목 분류, 과거 비용 스냅샷과 최신 가격 기준의 차이를 Pickle namespace 안에서 정정한 뒤 재감사한다.
2. **전체 원정 총액 완성 병원은 0곳으로 유지한다.** 현재 왕복 운임은 판매처 목록 관측, 실제 발권/결제·의사 처방·재고·같은 날짜의 숙박 등이 충분히 일치하지 않는다. 부분 소계는 제공할 수 있지만 종합 최저가 순위에 섞지 않는다.
3. **기존 레코드·필드·이력은 삭제하거나 덮어쓰지 않는다.** 정규화용 신규 필드를 optional로 추가하고, 과거 총액은 과거 스냅샷으로 보존한다.
4. **가격 비교와 여행 실행 가능성 판정을 분리한다.** 공식 가격표가 확인된 병원도 비거주 방문객 처방·실제 예약·재고·처방량·수령 경로가 확인되지 않으면 여행 총액 후보로 확정하지 않는다.
5. Pickle은 자체 branch에서 원본 조사 파일을 수정하고, GPT는 후속 commit을 받아 재검증한다. main 통합·앱 반영·APK 빌드는 프로젝트 총괄 승인 뒤 별도 단계로 둔다.

## 2. 비용 구조 정규화 결정안

### 2.1 숙박비 23건

23개 병원 모두 다음 식이 정확히 성립한다.

`costTotals.A.lodgingYen - costBreakdown.lodging.amount = costBreakdown.lodging.extraTransferYen`

즉 호텔 요금 자체의 충돌이 아니라 숙소↔클리닉 왕복 추정 이동비가 `lodgingYen`에 합산된 필드 분류 문제다.

차액 분포: ¥420 × 12건, ¥340 × 6건, ¥520 × 3건, ¥620 × 1건, ¥580 × 1건. 23개 전체 clinicId는 GPT 감사 보고서의 4.2절에 기록했다. 이 값들은 `extraTransferAssumption`에서 추정으로 표시되므로 실제 교통비로 확정 승격하지 않는다.

**신규 선택 스키마 제안(기존 키 보존):**

- `costBreakdown.lodging.amount`: 숙소 요금만 보관.
- `costBreakdown.clinicLocalTransfer`: 숙소↔병원 왕복 이동비 객체를 신규 optional 필드로 추가. 최소 `amount`, `currency`, `roundTrip`, `status`, `sourceUrl`, `checkedAt`, `assumptions`를 포함하며 추정이면 `status=estimated` 또는 기존 enum에 해당하는 추정 상태를 사용한다.
- `costTotals.{A|B|C}.lodgingYen`: 숙소 요금만 반영.
- `costTotals.{A|B|C}.clinicLocalTransferYen`: 신규 optional 합계 항목으로 분리.
- 기존 `lodging.extraTransferYen`은 하위 호환과 추적을 위해 남겨 두고, 신규 정규화 필드로 옮긴 후 deprecated/legacy provenance로 표시한다. 기존 앱이 이 필드를 더하는지 확인하기 전에는 삭제하지 않는다.

총액 계산은 숙박과 클리닉 이동을 각각 한 번만 합산해야 한다. 기존 `japanLocalTransportYen`에 이미 같은 이동 구간이 들어간 레코드는 중복 계산하지 않는다. 23건의 원본 숫자는 그대로 보존하고 정규화 파생값으로 분리한다.

### 2.2 약값 4건

| 병원 / 시나리오 | 최신 비교 기준 | 가격 유형 | 총괄 처리 |
|---|---:|---|---|
| Kyoto Ginza Biyo C | ¥209,400 | 4펜 공식 단가 조합으로 산출한 혼합 12펜 파생값 | `derived`·`provisional`; 공식 혼합 패키지나 확정 최저가로 표시 금지 |
| Shimura Skin A | ¥137,280 | 한국 방문객 전용 공식 12펜 가격 | 공식 게시 가격 후보로 유지; 의사 처방량은 별도 조건 |
| Shimura Skin B | ¥179,520 | 한국 방문객 전용 공식 12펜 가격 | 공식 게시 가격 후보로 유지; 의사 처방량은 별도 조건 |
| MEGACLI A | ¥76,870 | 공식 90일 가격, 진찰료 포함 | 온라인 가격 후보로 유지; 여행객 자격·수령 조건 확인 전 여행 순위에서 제외 |

Kyoto 가격표는 4펜 세트와 1년 지속 구독 가격을 별도 제시한다. 12펜·혼합 C 환산은 공식 묶음 가격이 아니며, 1년 구독 가격은 1회 단기 여행 비교와 다른 상품 조건이므로 기본 A/B/C에 섞지 않는다.

Shimura는 한국 방문객 전용 가격표, 한국어 안내, 통역 동반 진료 절차가 확인된다. 다만 가격 표시가 의사 처방량을 보장하지 않는다. 따라서 가격 후보는 공식으로 관리하되 실제 12펜 처방은 진료 후 결정이라는 상태를 붙인다.

MEGACLI는 90일 가격에 진찰료가 포함되고 냉장배송료가 별도다. 공식 페이지는 의사가 용량·기간을 결정하고 희망 계획으로 처방되지 않을 수 있다고 명시한다. 한국 비거주자의 온라인 진료 적격성, 일본 내 체류 필요 여부, 호텔 배송 허용 여부가 확인되기 전에는 일본 원정 후보 총액에 포함하지 않는다.

### 2.3 가격 필수 분류

모든 가격에 최소한 다음 속성을 구분한다.

- `priceTier`: official / official_secondary_route / secondary / derived / candidate / unknown
- `packageType`: published_bundle / unit_4pen / published_90day / annual_subscription / derived_4pen_x3 / derived_mixed / unknown
- `pens`, `dose`, `durationMonths`, `taxIncluded`, `consultationIncluded`, `shippingIncluded`, `checkedAt`

공식 12펜 상품, 4펜×3 산술 환산, 90일 상품, 연간 구독, 혼합 조합은 별도 상품 유형으로 저장한다. 동일 용량·펜 수·기간·진료 방식·비용 포함 범위가 맞지 않으면 동일 순위에 넣지 않는다.

## 3. 병원 방문객 자격·실행 가능성 상태 분리

각 병원은 아래를 별도 상태로 보유한다.

- `visitorPolicy.status`: eligible / ineligible / conditional / unconfirmed / not_applicable
- `appointmentStatus`: confirmed / available_to_book / unconfirmed / unavailable
- `stockStatus`: available / limited / out_of_stock / unconfirmed
- `prescriptionStatus`: doctor_assessment_required / prescribed / not_prescribed / unconfirmed
- `pickupStatus`: clinic_pickup / hotel_delivery / domestic_shipping / unconfirmed
- `actuallyBookable`: 실제 날짜·시간 예약 또는 결제 가능성이 확인된 경우에만 true

`infeasible`는 비거주 처방 불가, 해당 용량 취급 불가, 영업 중단, 날짜상 이동 불가능 등 하드 blocker가 직접 확인될 때만 사용한다. 정책/예약/재고 중 하나라도 미확인이면 `pending` 또는 `conditional`로 남긴다.

### 3.1 MIL CLINIC OSAKA

방문객 전용 페이지는 모든 국적 방문객이 의사의 의학적 판단에 따라 처방받을 수 있다고 안내한다. 따라서 비거주자 처방 불가를 이유로 한 Pickle의 `infeasible`는 철회하고 방문객 자격을 `conditional`로 재평가한다.

수령 방식에 따라 서류·절차를 나눠야 한다.

- **대면 진료·클리닉 픽업:** 방문객 전용 안내는 일본 체류일의 대면 예약, 의사 진료, 처방 및 재고가 충족되면 당일 수령 가능하다고 안내한다. 이 경로는 사전 온라인 진료가 필요 없고, 방문객 FAQ에는 신분증/의료증명서 제출 불필요로 기재돼 있다.
- **출국 전 온라인 진료·호텔 배송:** 별도 국제 방문객 안내는 출국 전 온라인 상담·결제, 여권 기반 본인 확인, 냉장 배송 및 호텔의 사전 수령 동의를 안내한다. 호텔 배송은 예약명과 수령자명이 일치해야 하며 호텔이 냉장 택배를 받을 수 있어야 한다.
- **재고·수량:** 12.5mg 이상 또는 10상자 이상은 방문 전 LINE으로 날짜·용량·수량을 알려 재고/보증금을 확인한다. 1상자=2펜. 방문객 12펜 가격은 7.5mg ¥88,000 / 10mg ¥118,000 / 12.5mg ¥157,000(세금 포함)이다. 실제 처방량은 의사가 결정하고 재고에 따라 달라진다.
- **정책 기록:** 여권은 호텔 배송/출국 전 온라인 진료 경로에서 요구된다고 기록한다. 대면 픽업 경로의 서류 불필요 안내와 하나의 전역 boolean으로 합치지 않는다.

### 3.2 Shimura Skin Clinic

한국 방문객 전용 가격표 및 예약·통역 진료가 확인된다. visitorPolicy는 eligible 단정이 아니라 conditional(방문객용 안내·예약 절차 있음, 의사 진찰·수량 결정 필요)로 관리한다. 가격 A/B는 12펜 공식 게시 가격으로 보존하지만 실제 12펜 처방은 보장하지 않는다.

### 3.3 MEGACLI

90일 공식 가격 및 냉장배송 가격은 독립적으로 기록하되, 일본 비거주 방문객의 온라인 처방 적격성·실제 일본 내 물리적 체류 필요·호텔/영업소 수령이 확인될 때까지 visitorPolicy=unconfirmed, 여행 총액 후보 제외로 관리한다.

### 3.4 Slim Clinic 증명서

2026-12-20 갱신 공식 FAQ는 처방을 받는 모든 환자에게 증명서 발급이 필수이고 ¥3,300은 약값과 별도이며 예약 시 제외할 수 없다고 안내한다. 반면 공통 지침에는 2026-12-16 직접 이용 경험이 선택 비용으로 기록돼 있다. 둘 중 하나를 삭제하지 않고 `certificatePolicy=conflicting`을 유지한다.

표시 기준은 두 가지를 나눈다.
- 공식 FAQ 정책 기준: 약값+¥3,300.
- 직접 이용 경험 기준: 사용자가 증명서를 선택하지 않은 경우를 가정한 참고 계산. 이 계산은 현재 공식 예약 정책의 예외로 확정하지 않는다.

정책이 직접 확인될 때까지 Slim 총액은 `complete`로 승격하지 않고, 확정 최저가 순위에서도 보류한다. Lapis의 ¥3,000 증명서는 요청 시 발급으로 공식 안내돼 있으므로 optional이며 기본가에서 제외한다.

## 4. 여행 가능성과 총비용 표시

1. 예약창의 실제 날짜·시간, 왕복 운항/운임, 현지 이동 구간, 숙박 날짜, 재고, 처방 가능 수량, 수령 장소가 모두 맞아야 실행 가능/완전 총액으로 판정한다.
2. 항공권 검색 목록 또는 과거 운임은 실제 결제/발권이 아니므로 `actuallyBookable=true`로 표시하지 않는다.
3. Slim Osaka 당일치기는 시간표 산술상 가능성과 실제 예약 가능성을 분리해 `conditional/time_feasible`로만 보인다. 1박 시나리오는 귀국편 시간이 비어 있으므로 `pending`.
4. 총액 `complete`는 필수 항목 전체가 동일 날짜·일정·처방 계획에서 확인되고 미확인/추정이 없을 때만 허용한다.
5. 그 전에는 동일 조건의 약값 또는 확인된 비용 소계를 별도 화면/그룹으로 제공할 수 있으나 종합 최저가 순위로 표시하지 않는다.

## 5. Pickle PR #34 수정 요청 순서

1. MIL의 비거주자 불가 blocker를 제거하고 수령 경로별 visitor/document 정책을 분리한다.
2. Slim Osaka 1박 귀국편 시간 미확인 상태를 pending으로 바꾸고, day trip은 시간상 가능과 예약 미확인을 분리한다.
3. Slim 증명서 상태를 conflicting으로 병기하고 공식 FAQ 기준/직접 이용 기준 계산 시나리오를 분리한다.
4. 4개 약값은 최신 공식 가격의 상품 단위와 과거 snapshot을 분리한다. 원본 값은 삭제하지 않는다.
5. 23개 숙박비는 호텔 요금과 숙소↔클리닉 이동 추정액을 분리하는 optional schema proposal을 반영하고, 기존 앱 합산 규칙을 확인한다.
6. 병원 자격·진료시간·예약 근거 URL과 항공/교통 근거 URL을 별도 필드로 둔다.
7. split JSON, recordCount, SHA-256, manifest, 합계 재계산 및 기존 앱 하위 호환 테스트 결과를 PR에 첨부한다.

## 6. 승인 게이트

Pickle/Muse 자체 branch에서 정정된 결과가 제출된 뒤 GPT가 다시 검증한다. 총괄은 세 팀의 동일 비교키와 최신 출처를 대조한 뒤 채택 여부·main 병합·앱 schema/loader 변경을 별도 승인한다. 그 전에는 이 제안서를 데이터 채택 또는 main 반영으로 간주하지 않는다.

## 7. 공식 출처

- Kyoto Ginza Biyo 공식 가격표: https://kyoto-sclinic.com/price-page/
- Shimura Skin Clinic 한국 방문객 안내·가격표: https://www.shimuraskinclinic.jp/beauty/diet/GLP1KOREA.html
- MEGACLI 공식 90일 가격·배송 안내: https://megacli.jp/2026/08/mounjaro-drug-price/
- MIL 방문객 전용 진료·가격·수령 안내: https://milc.info/mnj/inbmnj/inbmnj.html
- MIL 공식 국제 방문객 예약·여권·호텔배송 안내: https://mil-clinic.com/lp/mounjaro/
- Slim Clinic 공식 FAQ: https://kr.slim-clinic.beauty/guide/
- Pickle 4대 기능 조사 PR: https://github.com/taebong85/JapanMounjaroPublicData/pull/34
- GPT 독립 감사 PR: https://github.com/taebong85/JapanMounjaroPublicData/pull/35
