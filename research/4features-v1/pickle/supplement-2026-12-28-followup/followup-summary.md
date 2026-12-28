# PR #34 v1.1 후속 보완 검증 요약 — 잔여 오류 수정·최종 보완 (2026-12-28)

- 작업: 지시 「[Pickle] PR #34 잔여 오류 수정·최종 보완 검증 지시 v1.1」 즉시 1회 실행
- 브랜치: `pickle/4features-v1-2026-12-28` · PR: https://github.com/taebong85/JapanMounjaroPublicData/pull/34
- 기준 커밋: 직전 Pickle 커밋 `dbf7cbf55bfdb0d8adf7c26ec811fad43c920211`
- 최신 main 동기화: `git fetch origin` → `origin/main` = `7219734e21d0f8b8f7ac88c0b70a671d478f5066` (지시문 기준과 동일, 2026-12-28 09:30 Muse 정기 체크) → `git merge --no-ff origin/main`으로 충돌 없이 병합(기존 PR #34 파일·커밋 전부 보존, Muse 이력·루트 `data/manifest.json` 덮어쓰기 없음)
- 확인 시각: **2026-12-28 10:57 ~ 11:02 KST (+09:00)** — 아래 모든 `checkedAt`은 실제 확인 시각이며 생성 시각과 구분한다.
- 원칙: 기존 30개 핵심 보완 대상(A~E) 재조사·재변경 없음 · `data/`·루트 `manifest.json`·앱·UI·APK·정기조사 변경 0줄 · 개인정보·중국·Gemini·실제 지출·영수증·예약번호 0건 · 새 PR 생성·브랜치 삭제·`reset --hard`·force push·main 직접 수정/병합 없음.

---

## 1. 수정 전후 요약표

| # | 대상 | 필드·파일 | 수정 전 | 수정 후 | 판정·근거 |
|---|---|---|---|---|---|
| ①-1 | `clinic\|mill_clinic_osaka__1_night` | `trip-feasibility.json` — verdict·arithmeticFeasible·blockers·checkedAt | verdict `feasible` · arithmeticFeasible `true` · blockers `[]` | verdict **`pending`** · arithmeticFeasible **`null`** · actuallyBookable `unverified` · blockers **`["귀국편 출발·도착 시각 미확인"]`** | 참조 코리도어 `corr-flight-icn-kix-20270302-0303-1night-jinair1450`의 귀국편(2027-03-03) 시각이 null → 산술 계산 불가. Jin Air 3/3 KIX→ICN 정기편 후보(공개 시간표)는 보이나 검색 목록의 '최저 결합 귀국편' 편명·시각 미표시 |
| ①-2 | `clinic\|slim_clinic__1_night` | 동일 | 동일(verdict `feasible` · `true`) | 동일(**`pending`** · **`null`** · blockers 추가) | 동일 — 같은 코리도어 참조 |
| ①-3 | `trip-feasibility.json` 요약·규칙 | `summary.clinicVerdictCounts`, `clinicVerdictByTripType`, `judgmentRules.returnTimeRule20261228_followup` | pending 314 · conditional 98 · infeasible 20 · feasible 4 (1_night\|pending 111 · 1_night\|feasible 2) | pending **316** · conditional 98 · infeasible 20 · feasible **2** (1_night\|pending **113** · 1_night\|feasible **0**) | 집계 재계산. 436개 시나리오·31개 코리도어 자동 검사 → **귀국 시각 없는 feasible 시나리오 0건(PASS)** |
| ②-1 | `niigata_shimura_skin` | cross-check `4F1-01715` visitor.foreignPatientAccepted + availability `visitorPolicy.observedValue` | `unconfirmed` / unverified / none / 제3자 칼럼 | **`true`** / single_source / official_page / GLP1KOREA.html | 공식 한국 방문객 페이지: 한국 여행객 특별 가격·예약·진료 안내 |
| ②-2 | 동일 | `4F1-01716` visitor.nonResidentPrescription + `visitorPolicy.nonResidentPrescription` | `unconfirmed` / unverified / none | **`eligible`** / single_source / official_page (의사 판단 조건 명시) | 공식: '일본에 체류하는 동안 필요한 양의 의약품을 처방'. 외국인 진료 가능과 비거주자 처방 가능을 무조건 동일시하지 않고 의사 판단 범위로 한정 |
| ②-3 | 동일 | `4F1-01717` visitor.koreanSupport | `unconfirmed` / unverified | **`true`** / single_source / official_page | 공식 한국어 페이지·'진료 시 통역이 제공됩니다'·UCHIDA 통역 |
| ②-4 | 동일 | `4F1-01719` visitor.twelvePensAvailable | `null` / not_checked | **`unconfirmed`** / single_source / official_page | 12펜 가격표는 게시되나 '12펜 희망해도 담당 의사 판단에 따라 체류 기간 필요량만 처방될 수 있음' → 12펜 처방 보장 아님(unconfirmed) |
| ②-5 | 동일 | `4F1-01711~01714` price.12.5mg.1pen/4pens/12pens·price.C.mixed12pens | `null` / unverified / checkedAt null / sourceUrl null | `null` / unverified 유지 · sourceUrl GLP1KOREA · checkedAt 11:02 · notes '10mg까지 게시, 12.5mg 이상 미공개' | 공식 한국 방문객·일반 일본 가격표 모두 10mg까지 — 12.5mg 이상 가격·처방 조건 비공개 |
| ②-6 | 동일 | availability `prescriptionStatus` (+ `4F1-01716` notes) | status `unverified` · note '처방 가능성·조건 미확인.' | status **`doctor_decides`** · note 공식 문구 인용(처방 여부·용량·수량 의사 판단, 보장 아님) | 공식 방문객 페이지·예약 페이지 문구 |
| ②-7 | 동일 | `4F1-01721` booking.method + availability `appointmentStatus.bookingMethod` | '온라인 가능(LINE 비디오 통화)' / pickle_record / 제3자 칼럼 | **'공식 온라인 예약 페이지(방문 진료 예약) — 성명(한글·영문, 여권 영문명), 영문 한국 주소, 이메일, 전화번호 입력'** / official_page / /reservation/ | 공식 예약 페이지 확인. 제3자 칼럼의 LINE 비디오 통화 기록과 불일치 → 공식 기준 갱신 |
| ②-8 | 동일 | `4F1-01720` stock.status + availability `stockStatus` | `null` / unverified / checkedAt null | `null` / unverified 유지 · sourceUrl GLP1KOREA · checkedAt 11:02 · '공식 페이지 재고 언급 없음' | 공식 페이지 재확인 결과 재고 정보 없음 → 미확인 유지 |
| ②-9 | 동일 | `4F1-01723` pickup.sameDayPickup + availability `pickupStatus.status/sameDayPickup` | status `unverified` · value `null` / unverified | status **`clinic_pickup`** · value **`true`** / single_source / official_page | 공식: '진료비 및 약제비를 결제하신 후, 약품과 의약품 휴대 증명서를 수령해 주세요' |
| ②-10 | 동일 | `4F1-01724` pickup.hotelDelivery + `pickupStatus.hotelDelivery` | `null` / unverified / checkedAt null | `null` / unverified 유지 · sourceUrl GLP1KOREA · checkedAt 11:02 · '공식 페이지 호텔 배송 언급 없음' | 미확인 유지 |
| ②-11 | 동일 | `4F1-01725` pickup.shipping + `pickupStatus.shipping` | '전국 무료' / pickle_record / 제3자 칼럼 | **'送料無料(일반 일본 가격표 표기 — 배송 조건·범위 미기재)'** / official_page / /price/diet-ladysthinhair.html | 일반 일본 가격표 '※送料は無料です。' 공식 표기 확인(한국 방문객 페이지 미기재) |
| ②-12 | 동일 | `cross-check-records.json` 요약, `clinic-availability-status.json` 요약 | single_source 1161 · unverified 3590 · not_checked 480 · conflicting 1 / doctor_decides 25 · clinic_pickup 18 | **single_source 1166 · unverified 3586 · not_checked 479 · conflicting 1** / **doctor_decides 26 · clinic_pickup 19** | Shimura 10건 상태 변경·availability 2개 상태 변경에 따른 집계 재계산 + part-01.json bytes·sha256 갱신 |
| ③-1~3 | `mill_clinic_osaka` A/B/C delivery | `cost-gaps/part-01.json` `4F2\|mill_clinic_osaka__A/B/C\|delivery` | amount 0 · not_applicable · note에 '클리닉 수령 시 배송비 0'만 있고 경로 구분 필드 없음(pickupPathId 없음) | amount 0 · not_applicable 유지 + **`pickupPathId: "clinic_pickup"`**, `pickupPathLabel`, `pathScopeOnly: true`, `excludedAlternativePath{hotel_delivery, sixBoxOrLess ¥2,200, sevenBoxOrMore ¥3,300, remoteAreaExtraYen ¥1,500, remoteAreaStatus conflicting, includedInThisRecord:false}`, note·sourceUrl·checkedAt 갱신 | 경로 1(방문 진료·클리닉 직접 수령) 전용 배송비 ¥0. 경로 2(호텔 배송) 배송비는 이 레코드·시나리오 합계에 미포함 |
| ③-4~6 | `mill_clinic_osaka` A/B/C localTransfer | `4F2\|mill_clinic_osaka__A/B/C\|localTransfer` | amount null · unverified · note만 있음 | amount null · unverified 유지 + **`pickupPathId: "clinic_pickup"`**, `pathScopeOnly: true`, note '경로 1 전용 · 경로 2는 병원 방문 없음으로 병원 왕복 이동비 미적용·합산 금지' | 경로 1에만 병원 왕복 추가 이동비(금액 미확인) |
| ③-7 | `mill_clinic_osaka` 수령 경로 파일 | `supplement-2026-12-28/mil-clinic-paths.json` | pathId만 있고 pickupPathId·경로 간 비용 분리 검증 블록 없음 | `paths[0].pickupPathId: "clinic_pickup"`, `paths[1].pickupPathId: "hotel_delivery"`, `costGapRefs20261228`, **`costSeparation20261228Followup`**(경로 1/2 비용·조건·12펜 실효 합계·`aggregationVerification{pathsCombinedInAnyTotal:0, doubleCountedDeliveryFee:0, doubleCountedHospitalTransfer:0}`) 추가 | 두 경로 비용 합산 금지·병원 왕복 이동비 중복 반영 금지. 홋카이도·오키나와 +¥1,500은 conflicting 유지 |
| ③-8 | 권장 스키마 | `recommended-schemas.json` | pickupPathId 없음 | `feature2CostGapItem.properties.pickupPathId`(optional enum) · `feature2OptionalPickupPathFields` · `compatibility.proposedCollections[supplementFollowup]` · `supplementFollowupNote2026_12_28` 추가 | 선택(optional) 필드 제안, 기존 스키마·앱 로더 무변경 |

> ④ 미해결 5항목은 새 공식 근거가 없어 **수정 0건**(기존 상태 보존) — 아래 4절 참조.

---

## 2. ① 1박 일정 실행 가능성 판정 오류 수정 상세

- 수정 대상: `clinic|mill_clinic_osaka__1_night`, `clinic|slim_clinic__1_night` (참조 코리도어 `corr-flight-icn-kix-20270302-0303-1night-jinair1450`).
- **귀국편 공식 운항 시간표 확인 시도(2026-12-28 11:00 KST)**:
  - 검색 목록(트립닷컴, 2026-12-27 08:16): 2027-03-02 Jin Air 20:40 ICN→22:25 KIX + 2027-03-03 **"Jin Air KIX→ICN 최저 결합 귀국편(편명·시각 확인 안 됨)"** — 왕복 ₩267,700.
  - 공개 시간표 참고: Jin Air KIX→ICN(2027-03-27까지) 매일 편성 후보 — LJ314 10:50→13:05(출처에 따라 11:05→13:10), LJ316 11:45→13:55, LJ330 14:50→16:50, LJ356 17:35→19:45, LJ368 17:50→19:50, LJ384 23:25→01:40(+1) (tto-korea.net, flight.info, flight.mustarddata.com).
  - **결론**: 정기편 후보는 여러 편이나, 검색 목록 운임에 결합된 귀국편이 어느 편인지 공식·목록 어디에서도 특정되지 않아 **정확한 2027-03-03 귀국편 시각은 미확인**. → 지시대로 pending 처리.
- 반영 필드:
  - `verdict: "pending"` · `arithmeticFeasible: null` · `actuallyBookable: "unverified"` · `blockers: ["귀국편 출발·도착 시각 미확인"]` · `assumptions: []` · `checkedAt: 2026-12-28T11:02:00+09:00` · `followupIssueId` · `followupNote20261228`.
  - 기존 `previousVerdict: "infeasible"`·`previousBlockers`·`supplementNote`(MIL) 는 **삭제하지 않고 이력으로 보존**. 이전 supplementNote의 산술(도착 09:15→진료 10:50)은 같은 코리도어를 쓰는 day_trip 기준이 1_night에 잘못 적용된 것임을 followupNote에 명시.
- **동일 코리도어 참조 다른 데이터**: 같은 코리도어를 참조하는 시나리오 총 28건(수정 2건 + 기존 유지 26건). 나머지 26건은 모두 conditional/infeasible로 feasible 없음 → 재조사·재변경 없음.
- **전체 자동 일관성 검사(436 시나리오 + 31 코리도어)**:
  - `verdict=feasible` 시나리오 2건(`clinic|mill_clinic_osaka__day_trip`, `clinic|slim_clinic__day_trip`) 모두 `returnSegment.departureTime`(18:00)·`arrivalTime`(20:15) 확인됨 → **귀국 시간 없는 feasible 시나리오 0건 PASS**.
  - 코리도어 31건 중 feasible 0건(conditional 12 · pending 17 · infeasible 2).
  - 오사카 당일치기 일정(`07:30` / `18:00` 검색 관측 기록)은 그대로 보존, `actuallyBookable=unverified`·운항 요일·실제 좌석 미확인 유지.
  - `judgmentRules.returnTimeRule20261228_followup`에 규칙 추가, `summary` 집계 재계산(pending 316·conditional 98·infeasible 20·feasible 2).

---

## 3. ② Shimura(しむら皮膚科クリニック, `niigata_shimura_skin`) 외국인 이용 상태 정렬

- 공식 근거(2026-12-28 10:58~11:00 KST 재확인):
  - 한국어 방문객 페이지: https://www.shimuraskinclinic.jp/beauty/diet/GLP1KOREA.html
  - 공식 온라인 예약 페이지: https://www.shimuraskinclinic.jp/reservation/
  - 일반 일본 가격표: https://www.shimuraskinclinic.jp/price/diet-ladysthinhair.html
- **6개 항목 정렬 결과** (`clinic-availability-status.json`의 `followupChecklist20261228.items[1~6]`와 `cross-check-records/part-01.json` 레코드가 동일한 observedValue·evidenceStatus·sourceUrl·checkedAt 사용):

| # | 항목 | 관찰값 | 상태 | 출처 | 비고 |
|---|---|---|---|---|---|
| 1 | 한국 여행객 진료 신청 가능 여부 | `true` | single_source / official_page | GLP1KOREA.html | 한국 여행객 특별 가격·예약·진료 안내 (`4F1-01715`) |
| 2 | 외국인 방문객 진료·예약 조건 | `eligible` | single_source / official_page | GLP1KOREA.html + /reservation/ | 예약 페이지: 성명(한글·영문, 여권 영문명), 영문 한국 주소, 이메일, 전화번호. 내원→통역 동반 진료→결제→수령 (`4F1-01716`·`4F1-01721`) |
| 3 | 실제 처방 여부는 의사 판단인지 | `doctor_decides` | single_source / official_page | GLP1KOREA.html + /reservation/ | "12펜의 처방을 희망하시더라도 담당 의사의 판단에 따라 일본 체류 기간에 필요한 수량만 처방될 수 있습니다" · "실제 처방 용량과 수량은 의사의 진찰 후 결정됩니다" — **보장 표현 없음** (availability `prescriptionStatus`, `4F1-01716` notes) |
| 4 | 12펜 희망 시 실제 12펜 처방 보장 여부 | **`unconfirmed`** | single_source / official_page | GLP1KOREA.html | 12펜 가격표는 게시(7.5mg ¥137,280·10mg ¥179,520)되나 처방 수량은 의사 판단 (`4F1-01719`) |
| 5 | 12.5mg 이상 가격·처방 조건 공개 여부 | `null` (published `false`) | unverified / none | GLP1KOREA.html (+ 일반 가격표) | 두 공식 가격표 모두 10mg까지 — 12.5mg 이상 미공개 (`4F1-01711~01714`) |
| 6 | 실제 재고·약품 수령 방법 확인 여부 | 재고 `null`(unverified) · 클리닉 당일 수령 `true` · 호텔 배송 `null`(unverified) · 배송비 `送料無料(일반 일본 가격표 표기)` | single_source / official_page | GLP1KOREA.html + 일반 가격표 | 공식: 결제 후 약품·의약품 휴대 증명서 클리닉 수령. 재고·호텔 배송은 공식 페이지 언급 없음 (`4F1-01720`·`4F1-01723`·`4F1-01724`·`4F1-01725`) |

- 외국인 진료 가능(`visitorPolicy.status=eligible_verified`)과 비거주자 처방 가능(`nonResidentPrescription=eligible`)을 무조건 동일시하지 않고, 공식 페이지가 명시한 조건(예약·여권 영문명·통역·의사 판단) 범위로 기록.
- **기존 12펜 약가 수정 결과(Shimura A ¥137,280 · B ¥179,520)는 중복 등록·재계산하지 않음** — 가격 레코드 `4F1-01705~01710`, `4F4-0162/0163` 등 B 보완 대상 무변경.
- 대조 요약 변경: single_source 1161→1166 · unverified 3590→3586 · not_checked 480→479 · conflicting 1 유지 / official_page 93→100 · pickle_record 633→631 · none 4029→4024. availability: prescriptionStatus doctor_decides 25→26(unverified 193→192), pickupStatus clinic_pickup 18→19(unverified 187→186). `allSixVerifiedCount 0`·`completeCostKnownCount 0`·`lowestCostRanking null` 유지.

---

## 4. ③ MIL(`mill_clinic_osaka`) 직접 수령·호텔 배송 비용 분리 검증

- 공식 근거: https://milc.info/mnj/inbmnj/inbmnj-ko.html · https://milc.info/mnj/inbmnj/inbmnj-ja.html · https://mil-clinic.com/lp/mounjaro/ (2026-12-28 11:01 KST 재확인)
- **경로 1 (`clinic_pickup`) — 방문 진료·클리닉 직접 수령**:
  - `cost-gaps/part-01.json`의 `4F2|mill_clinic_osaka__A/B/C|delivery` = amount **0** · `verificationStatus: "not_applicable"` · **`pickupPathId: "clinic_pickup"`** · `pathScopeOnly: true`.
  - 현지 추가 이동비(`localTransfer`, A/B/C)는 **별도 항목**(amount null · unverified) + `pickupPathId: "clinic_pickup"` · 경로 1 전용 명시.
  - **호텔 배송비 미포함**: `excludedAlternativePath.includedInThisRecord: false`.
- **경로 2 (`hotel_delivery`) — 출국 전 온라인 진료 후 호텔 냉장 배송**:
  - 1박스 = 2펜 · A/B/C 12펜 = **6박스**.
  - 배송비: **6박스 이하 ¥2,200 / 7박스 이상 ¥3,300**(세금 포함) — `mil-clinic-paths.json` `costSeparation20261228Followup.path2HotelDelivery`.
  - 홋카이도·오키나와 1포장당 +¥1,500: 한국어·일본어 방문객 페이지(가능·추가요금) ↔ 일반 LP 영문(excl. Okinawa & Hokkaido) → **`conflicting` 유지**.
  - 조건: 출국 전 온라인 진료(Google Meet, 日·英) · 진료 시작 시 여권 사진면 제시 · 출국 전 카드 결제(1회 10만엔 한도·분할 가능) · 호텔에 냉장 의약품 배송 사전 연락 필수 · 수취인 이름 = 호텔 예약자 이름 정확히 일치 · 사가와 익스프레스 냉장 배송.
  - **병원 왕복 이동비 중복 반영 금지**: `hospitalRoundTripTransferIncluded: false` (호텔 배송은 병원 방문 없음).
  - 12펜 실효 합계: 경로 1 약값만(7.5mg ¥88,000 / 10mg ¥118,000 / 12.5mg ¥157,000 / 15mg ¥196,000), 경로 2 약값+¥2,200(7.5mg ¥90,200 / 10mg ¥120,200 / 12.5mg ¥159,200 / 15mg ¥198,200). 두 경로 합계는 서로 더하지 않음.
- **합산·중복 계산 검증(PASS)**: `pathsCombinedInAnyTotal: 0` · `doubleCountedDeliveryFee: 0` · `doubleCountedHospitalTransfer: 0` · 시나리오별 cost-gaps delivery amount `{A:0,B:0,C:0}` 유지 · cost-gaps 금액·건수·상태 변화 없음(`completeClinics 0` 유지).
- `recommended-schemas.json`: `feature2CostGapItem.properties.pickupPathId`(optional enum) · `feature2OptionalPickupPathFields` · `compatibility.proposedCollections[supplementFollowup]` 추가.

---

## 5. ④ 미해결 5항목 최종 상태 점검 (새 공식 근거 없음 → 기존 상태 보존, 수정 0건)

| # | 항목 | 최종 상태 | 재확인 결과(2026-12-28 11:00~11:02 KST) | 수정 여부 |
|---|---|---|---|---|
| 1 | `kyoto_ginza_biyo` 외국인 방문객 처방 조건, `¥50,000 이상 결제 시 상담료 면제` 문구 | `visitorPolicy unconfirmed` · 상담료 문구 **불명확** | 공식 가격표(kyoto-sclinic.com/price-page/)에 외국인 방문객 문구 없음. 기본 진찰료 표에 `※¥50,000-以上会計の場合 カウンセリング料 無料 診察料` 행 그대로 — 원문 해석 불명확 유지 | 없음(보존) |
| 2 | `mill_clinic_osaka` 실제 예약 슬롯·용량별 재고·의사 처방량 결정 조건 | 슬롯 `booking_channel_known_slot_unverified` · 재고 `stock_info_recorded_unverified_current`(실시간 미확인) · 처방 `doctor_decides` | 공식 방문객 페이지: 예약 슬롯·실시간 용량별 재고·개별 처방 승인은 공식 페이지에 없음(미확인 유지). 처방 여부·용량·수량은 의사 판단(공식, 이미 doctor_decides 반영) | 없음(보존) |
| 3 | `ecru_clinic_kyoto` 채혈 비용 ¥3,300 vs ¥5,500 | **`conflicting` 유지** | 영문 공식(¥3,300, 'if you wish, or if the doctor considers it necessary') ↔ 일본어 공식(採血検査 任意 ¥5,500) 불일치 지속 | 없음(보존) |
| 4 | `baba_totalcare` 10mg+ 재고·사전 LINE 상담 정책 | **`conflicting` 유지** | 일본어 공식('7.5mg までは当日お持ち帰り… 10mg 以上は在庫がございませんので、LINE より事前にご相談ください') ↔ 한국어 공식('10mg 이상도 예약 페이지에서 예약, 재고에 따라 준비 시간') 불일치 지속 | 없음(보존) |
| 5 | `panstar_miracle` 2027-03-02 vs 03-03 종료 공지 차이 | **`conflicting` 유지** · 코리도어 `infeasible` 유지 | 공식 영문 공지(2026-12-08): Dock Period February 11 – March 2, 2027 / Resumption March 3, 2027 ↔ 일본어 공식 최신정보(2026-12-24): パンスターミラクル号 2027年2月11日~3月3日 — 발표일·적용기간 구분 기록 유지. 어느 표기든 조사기간(2/15~3/3) 왕복 사용 불가 | 없음(보존) |

- 규칙 유지: `official` / `derived` / `estimated` / `unverified` / `conflicting` / `listing_observed` 및 `finalPrice: null`(414/414) · `complete` 0곳 · `lowestCostRanking: null`.

---

## 6. 기존 데이터 보존·격리 확인

- **이미 완료한 30개 핵심 보완 대상 재변경 0건**:
  - A. 숙박비·병원 이동비 분리(218곳 전수, extraTransferYen 30곳, 혼입 23건, 0원 7건, `estimated` 유지) — 변경 없음.
  - B. 마운자로 약가 4건(Kyoto C ¥209,400 / Shimura A ¥137,280 / Shimura B ¥179,520 / MegaCli A ¥76,870) — 변경 없음(Shimura 12펜 가격 레코드·price-verification 무변경).
  - C. MIL 클리닉 2개 수령 경로 독립 확인 — 기존 내용 보존 + ③에서 비용 분리 필드만 추가.
  - D. Slim Clinic 증명서 정책 `conflicting` 유지 — 변경 없음.
  - E. 218개 병원 6필드 상태표 구조 유지 — Shimura 1곳의 상태값만 ②에서 정렬(구조·필드 동일).
- `supplement-2026-12-28/change-records.json`(40건) 및 기존 supplement 파일 7개 **삭제·재작성 없음**(`mil-clinic-paths.json`만 추가 블록 append).
- `data/`·루트 `manifest.json`·앱·UI·APK·정기조사·Muse/GPT namespace **변경 0줄**.
- 모든 수정에 previousValue/proposedValue/reason/sourceUrls/checkedAt/verificationStatus/formula/unresolvedNotes 기록(`issue-resolution.json` 29건: 수정 24건·무변경 5건).

---

## 7. 신규·수정 파일

- **신규 폴더**: `research/4features-v1/pickle/supplement-2026-12-28-followup/`
  - `issue-resolution.json` (이슈 29건)
  - `followup-summary.md` (이 문서)
- **수정 파일(기존 23개 중 11개 + manifest)**:
  - `trip-feasibility.json`
  - `cross-check-records/part-01.json`, `cross-check-records.json`
  - `supplement-2026-12-28/clinic-availability-status.json`
  - `cost-gaps/part-01.json`, `cost-gaps.json`
  - `supplement-2026-12-28/mil-clinic-paths.json`
  - `recommended-schemas.json`
  - `sources.json`
  - `report.md`, `unverified-and-conflicts.md`
  - `manifest.json` (파일 목록 23→25, 크기·SHA-256 재계산)
- 변경 없음: `cost-gaps/part-02~05.json`, `cost-gaps/scenario-summaries.json`, `cross-check-records/part-02.json`, `price-verification.json`, `supplement-2026-12-28/change-records.json` 외 supplement 5개.

---

## 8. 최종 검증 결과

| 검증 | 결과 |
|---|---|
| 모든 JSON 파싱 | PASS (25개 제출 파일 전부) |
| 중복 ID | 0건 (recordId·gapId·scenarioId·corridorId·issueId·changeId) |
| 필수 필드 누락 | 0건 (`issue-resolution.json` 29건 × 14필드 포함) |
| 기존 스키마 호환 | PASS (기존 키 삭제 0, 추가는 optional/append) |
| 각 JSON 크기 | 전부 < 1MiB |
| 귀국 시각 없는 `feasible` 시나리오 | **0건** (feasible 2건 모두 귀국 18:00/20:15 확인) |
| 경로별 배송비 합산·중복 계산 | **0건** (clinic_pickup 0엔 전용, hotel_delivery ¥2,200 별도) |
| `complete` 시나리오/병원 | 0 / 0 |
| `lowestCostRanking` | `null` |
| `finalPrice` | 414/414 `null` |
| 개인정보·중국·Gemini·실제 지출·영수증·예약번호 | 0건 |
| `manifest.json` SHA-256 | 25개 파일 전부 일치 (push 후 GitHub raw URL 재검증) |
| ④ 미해결 5항목 | 새 공식 근거 0건 → 기존 상태 보존(수정 0건) |

**핵심 수치(변경 전 → 후)**: 기능① single_source 1161→**1166** · unverified 3590→**3586** · not_checked 480→**479** · conflicting 1 / 기능② unpriced 451 · partial 203 · complete 0 (변화 없음) / 기능③ pending 314→**316** · conditional 98 · infeasible 20 · feasible 4→**2** / 기능④ 414건·finalPrice null 유지 / availability prescriptionStatus doctor_decides 25→**26** · pickupStatus clinic_pickup 18→**19**.
