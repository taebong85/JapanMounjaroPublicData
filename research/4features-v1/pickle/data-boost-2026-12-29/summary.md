# [Pickle] 4대 기능 데이터 보강 회차 보고 — F1·F2·F4 병원 가격·필수 비용

- 회차 ID: `2026-12-29-4features-data-boost-01`
- 팀: Pickle 조사팀 (namespace `pickle`, append-only)
- 기준 main: `e3be136f9a78e72d9efa32b39d8593451c89623d` (2026-12-29 18:17 manifest, 12/29 오전 통합 확정)
- 작업 브랜치: `pickle/4features-data-boost-2026-12-29`
- 조사 기간: 2027-02-15 ~ 2027-03-03 (1인, 대한민국 → 일본)
- 실제 조사 시각: 2026-12-29 21:11 ~ 21:18 KST (`checkedAt` 전건 `+09:00`)
- 생성 시각: 2026-12-29T21:20:42+09:00
- v1.1 개정 시각: 2026-12-29T21:45:31+09:00 (PR #57 최종 보완조사 — 추가 커밋, 기준 커밋 af7030a3)
- 변경 이력: `change-records.json`

## 0. v1.1 최종 보완 요약 (PR #57 최종 보완조사)

- **시나리오 상태 재평가**: 90건 전수를 원정 전체 총비용 완성도 기준으로 재평가 → `scenarioStatus` **partial 89 · unpriced 1 · complete 0**. 국제교통·현지이동·숙박 등 필수 항목이 미확인인 시나리오는 `complete`로 두지 않았다.
- **병원 내부 가격 확인도 분리**: `clinicPriceStatus` **complete 30 · partial 59 · unpriced 1** — 병원 내부 약값·진찰료 게시 가격 확인도만 나타내며 원정 전체 총비용·여행객 적격성과 별개다. (코요미 A/B는 `clinicPriceStatus=complete`이나 `visitorEligibilityStatus=ineligible`이다.)
- **코요미 클리닉 방문객 적격성 분리**: A/B/C 모두 `visitorEligibilityStatus=ineligible`(해외 도항 환자 최대 1개월·4펜 제한, 2026-12-25 공지). 공식 게시 가격(3개월 7.5mg ¥79,500·10mg ¥121,500·12.5mg ¥151,500 / 1개월 4펜 ¥27,000·¥41,000·¥51,000)은 가격 관찰값으로 보존. 예외(정기 통원·장기 체재·일본 거주) 해당 여부는 가정하지 않음.
- **DMM 4펜 단회 가격과 12펜 산술값 구분**: A ¥89,400 = 4펜 단회 ¥29,800 × 3, B ¥115,500 = 4펜 단회 ¥38,500 × 3 — `derived_4pen_x3` 산술 참고값이며 공식 12펜 패키지·실제 신규 구매 가능 가격 아님. 신규 신청은 단회 4펜만 접수(정기·묶음 구매 신규 접수 중지) → `twelvePenAvailabilityStatus=unconfirmed`, `visitorEligibilityStatus=unconfirmed`. 혼합 C는 구성별 근거가 없어 약값 미확인(null).
- **코요미 혼합 C 산식·단위 명확화**: ¥143,000 = 10mg 1개월(4펜) ¥41,000 + 12.5mg 2개월(8펜 = 4펜 ¥51,000 × 2 = ¥102,000) → `derived_component_sum`(공식 혼합 패키지 가격 아님). 공식 12.5mg 단일 용량 3개월 게시가 ¥151,500은 별도. 상세는 `unresolved-conflicts.json` UNC-02.

## 1. 요약 수치

| 항목 | 결과 |
|---|---:|
| F2 high/required/unverified 우선순위 목록 | **1,918건** (지시문 1,918건과 정확히 일치) |
| F2 후보 병원 | **30곳** |
| F2 A/B/C 시나리오 감사 | **90건** (30×3) |
| F2 시나리오 상태(원정 총비용 기준) | scenarioStatus: **partial 89 · unpriced 1 · complete 0** / clinicPriceStatus: complete 30 · partial 59 · unpriced 1 |
| F2 고우선 필수 gap 재확인 | **180건** 제출 (목표 ≥60) → resolved 111 · partially_resolved 41 · unverified 28 |
| F1 신규 관찰 | **239건** (sourceUrl 227건 · checkedAt 224건) |
| F1 기존 공통 시나리오 15개 재확인 | 15/15 가격 변동 없음·Muse와 숫자 일치 유지 / exact-key 일치 0 (양 팀 serviceType·pickupPath 불일치) |
| F1 신규 정확 일치 교차 비교쌍 | **18개** (목표 ≥15) |
| F4 병원 가격 단계 | **20건** (약값 10 + 진료·필수 수수료 10) · advertisedPrice 20 · checkoutPrice 0 · finalPrice 0 · actualExpense 0 |
| 공식 출처(직접 내려받음) | 54건 (전건 HTTP 200) |
| 미확인·충돌 | 20건 |

## 2. F2 우선순위 목록 (1,918건)

- 최신 main `data/four-features/cost-components/part-01~07.json` 7,449건에서 `priority=high` & `required=true` & `status=unverified` 필터 결과 **정확히 1,918건** (지시문과 차이 0).
- 비용 유형: `medicine` 643, `consultation` 621, `internationalTransport` 654
- 시나리오: A 637, B 638, C 643
- 전부 `sourceAgent=pickle`, `namespace=pickle`이며 Pickle 담당(약값 643·진료 621)과 Muse 영역(국제교통 654)을 함께 보존했다. 이번 회차 재확인은 병원 가격·진료 영역(약값+진료)에 집중했다.
- 파일: `f2-priority-list-part-01.json` (분할) + `f2-priority-list.json`(인덱스)

## 3. 후보 병원 30곳과 선정 기준

선정 기준(지시): 공식 약가 게시 여부 · A/B/C 용량 범위 · 지점별 취급 여부 · 방문객 정책 · 원정 후보 도시 연계.

가중 점수: A/B/C 3개 커버리지 +3 (2개 +2, 1개 +1) · 공식 가격 페이지 +2 · 방문객 정책 확인 +1 · 원정 코리도어 도시 +1 · 다지점 +0.5 · **F1 공통 15개 시나리오 소속 +2** · Pickle 소유 데이터 +0.5.

| # | clinicId | 병원 | 도시 | 기존 커버리지 | 이번 확인 | serviceType / pickupPath |
|---:|---|---|---|---:|---:|---|
| 1 | `slim_clinic` | 슬림클리닉 (AND미용외과·넥타클리닉) | 오사카(신사이바시)·후쿠오카(덴진)·도쿄 등 전국 | 3 | 3 | in_person / clinic_pickup |
| 2 | `baba_totalcare` | 바바 토털케어 클리닉 | 후쿠오카 가스가시 (대면 전용) | 3 | 3 | in_person / clinic_pickup |
| 3 | `ckk_online` | CKK 온라인 클리닉 | 도쿄 (100% 온라인 진료 → 일본 국내 냉장배송) | 3 | 3 | online / cold_delivery |
| 4 | `marugoto_beauty` | 마루고토 뷰티 | 도쿄 시나가와 — 온라인 진료 후 일본 국내 냉장택배 | 3 | 3 | online_or_clinic / delivery |
| 5 | `mill_clinic_osaka` | 밀 클리닉 오사카 | 오사카 주오구 니시신사이바시 | 3 | 3 | in_person / clinic_pickup |
| 6 | `lpc_tenjin` | LPC 라피스 텐진 | 후쿠오카 텐진 | 2 | 2 | clinic / unknown |
| 7 | `online_kabukuri` | 카부쿠리 (KABUKURI) 온라인 | 온라인 전국 | 3 | 3 | online / delivery |
| 8 | `auravita` | Auravita (온라인) | 온라인 | 3 | 3 | online / delivery |
| 9 | `kireipas_online` | 키레이패스 온라인 | 온라인 | 3 | 2 | online / delivery |
| 10 | `koyomi_clinic` | 코요미 클리닉 | 시나가와/요코하마 제휴 — 온라인 | 3 | 3 | online / delivery |
| 11 | `ub_clinic_online` | UB클리닉 온라인 | 온라인(일본) | 3 | 3 | online / delivery |
| 12 | `kyoto_ginza_biyo` | 긴자 미용클리닉 교토원 | 교토시 | 3 | 3 | in_person / clinic_pickup |
| 13 | `iwate_kitakami_ekimae` | 기타카미 역앞 내과 클리닉 | 기타카미시 | 3 | 3 | in_person / clinic_pickup |
| 14 | `muse_velvaere_nagoya` | 베르베레 혼진 나고야 (온라인) | 나고야시 나카무라구 | 3 | 3 | online / delivery |
| 15 | `muse_takimot_kyoto` | 다키모토내과 교토 | 교토시 | 3 | 3 | in_person / clinic_pickup |
| 16 | `muse_terase_nagoya` | 테라세 나야바시 (나고야) | 나고야시 나카구 | 3 | 3 | in_person / clinic_pickup |
| 17 | `muse_tokyofit` | 도쿄핏/스킨랩 고탄다 | 도쿄 고탄다 | 3 | 3 | online / delivery |
| 18 | `muse_kajiyama_kyoto` | 가지야마내과 교토 | 교토시 | 3 | 2 | in_person / clinic_pickup |
| 19 | `muse_clara_sapporo` | 클라라뷰티 삿포로 | 삿포로시 | 3 | 3 | in_person / clinic_pickup |
| 20 | `muse_okinawa_skincare` | 오키나와 스킨케어 나하 | 나하시 | 3 | 3 | in_person / clinic_pickup |
| 21 | `muse_mulbell` | 멀벨 온라인 도쿄 | 도쿄 (온라인) | 3 | 3 | online / delivery |
| 22 | `ecru_clinic_kyoto` | 에크루 클리닉 교토 | 교토시 나카교구 | 2 | 2 | in_person / clinic_pickup |
| 23 | `geunal_clinic` | 그날 클리닉 (그나르 미용클리닉) | 오사카 우메다·신사이바시 | 2 | 0 | in_person / clinic_pickup |
| 24 | `dmm_online` | DMM 온라인 클리닉 | 온라인 전용(일본) | 2 | 3 | online / cold_delivery |
| 25 | `mirai_medical_hakata` | 미라이 메디컬 클리닉 (하카타) | 후쿠오카 하카타 | 2 | 3 | in_person / clinic_pickup |
| 26 | `niigata_shimura_skin` | 시무라 피부과 클리닉 (니가타) | 니가타시 주오구 | 2 | 2 | in_person / clinic_pickup |
| 27 | `hyogo_oomikai_kobe` | 大美会クリニック 神戸院 | 고베시 주오구 | 2 | 2 | online / delivery |
| 28 | `kyoto_oomikai` | 大美会クリニック 京都烏丸院 | 교토시 | 2 | 2 | online / delivery |
| 29 | `okayama_oomikai` | 大美会クリニック 岡山院 | 오카야마시 기타구 | 2 | 2 | online / delivery |
| 30 | `no_name_beauty` | No Name Beauty (온라인) | 온라인 | 2 | 2 | online / delivery |

## 4. 90개 시나리오 감사 결과

- 시나리오 정의: **A** 7.5mg 3개월·12펜 / **B** 10mg 3개월·12펜 / **C** 10mg 1개월(4펜)+12.5mg 2개월(8펜).
- 약값 `verificationStatus`: official 36, derived 41, unverified 13
- 진찰료 `verificationStatus`: official 75, unverified 15
- 공식 12펜 패키지 게시가(`official`)·단가 산술 환산(`derived`)·미확인(`unverified`)을 분리했고, 혼합 C는 공식 판매·게시가 있을 때만 공식으로 두었다(이번 30곳 중 공식 혼합 세트 게시는 0건 → 모두 `derived_component_sum` 또는 `unverified`).
- 시나리오 상태(원정 전체 총비용 완성도 기준, v1.1 재평가): `scenarioStatus` complete **0** · partial 89 · unpriced 1. 국제교통·현지이동·숙박 등 필수 항목이 미확인이라 완전 총액(`complete`)을 만들지 않았다.
- 병원 내부 가격 확인도(별도 필드): `clinicPriceStatus` complete 30 · partial 59 · unpriced 1 — 병원 내부 약값·진찰료 게시 가격 확인도만 의미하며 원정 총비용·여행객 적격성과 별개.
- `visitorEligibilityStatus`: 코요미 클리닉 A/B/C = `ineligible`(해외 단기 방문객 최대 1개월·4펜 제한), DMM 온라인 A/B/C = `unconfirmed`(+ `twelvePenAvailabilityStatus=unconfirmed`). 공통 지침 상태값(`eligible`/`ineligible`/`conditional`/`unconfirmed`/`not_applicable`)만 사용.
- 코요미 혼합 C ¥143,000은 공식 혼합 패키지가 아닌 산술 계산값(`derived_component_sum` = 10mg 1개월 4펜 ¥41,000 + 12.5mg 2개월 8펜 ¥51,000×2); 공식 12.5mg 단일 용량 3개월 게시가 ¥151,500은 별도. DMM A/B ¥89,400/¥115,500은 `derived_4pen_x3` 산술 참고값이며 실제 신규 구매 가능 가격이 아니다. DMM 혼합 C는 미확인(null).

## 5. F2 고우선 필수 gap 재확인 (180건)

- 대상: 30개 병원 × A/B/C × (medicine, consultation) = **180건** (최소 60건 목표 초과).
- 결과: `partially_resolved` 41, `resolved` 111, `unverified` 28 (v1.1: DMM 혼합 C medicine 132,100 derived → 미확인(null) 재평가로 partially_resolved 1건·unverified 1건 이동)
- `resolved` = 공식 게시값으로 확인 / `partially_resolved` = 공식 단가의 산술 환산(derived) 또는 조건부 / `unverified` = 공식 페이지에서 찾지 못함.
- 파일: `f2-cost-recheck.json` (레코드마다 gapId·금액·통화·필수여부·근거·sourceUrl·checkedAt·resolution).

## 6. F1 기존 공통 시나리오 15개 재확인

| 시나리오 | Pickle 재확인 약값 | 기존 | Muse | 변동 | 근거 |
|---|---:|---:|---:|---|---|
| baba_totalcare\|A | 72,000 | 72,000 | 72,000 | 변동없음 | derived_2pen_box_x6 |
| ckk_online\|A | 64,500 | 64,500 | 64,500 | 변동없음 | official_12pen |
| ckk_online\|B | 82,500 | 82,500 | 82,500 | 변동없음 | official_12pen |
| ckk_online\|C | 93,500 | 93,500 | 93,500 | 변동없음 | derived_component_sum |
| lpc_tenjin\|A | 81,000 | 81,000 | 81,000 | 변동없음 | derived_4pen_x3 |
| lpc_tenjin\|B | 99,000 | 99,000 | 99,000 | 변동없음 | derived_4pen_x3 |
| marugoto_beauty\|A | 70,500 | 70,500 | 70,500 | 변동없음 | official_12pen |
| marugoto_beauty\|B | 92,500 | 92,500 | 92,500 | 변동없음 | official_12pen |
| marugoto_beauty\|C | 114,500 | 114,500 | 114,500 | 변동없음 | derived_component_sum |
| mill_clinic_osaka\|A | 88,000 | 88,000 | 88,000 | 변동없음 | official_12pen |
| mill_clinic_osaka\|C | 146,000 | 146,000 | 146,000 | 변동없음 | derived_component_sum |
| slim_clinic@slim_nagoya\|B | 111,600 | 111,600 | 111,600 | 변동없음 | derived_month_x3 |
| slim_clinic@slim_nagoya\|C | 140,600 | 140,600 | 140,600 | 변동없음 | derived_component_sum |
| slim_clinic@slim_osaka\|B | 111,600 | 111,600 | 111,600 | 변동없음 | derived_month_x3 |
| slim_clinic@slim_osaka\|C | 140,600 | 140,600 | 140,600 | 변동없음 | derived_component_sum |

- 15/15 가격 변동 없음, Muse 숫자와 15/15 일치 유지.
- 비교키 9요소 정렬 결과: canonicalProviderId·scenarioCode·dosePlan·pens·durationMonths·(Pickle)serviceType·pickupPath는 확정했으나, **Muse 관찰의 serviceType·pickupPath가 null**이고 slim_nagoya/slim_osaka는 clinicId가 브랜치 별칭이라 **exact-key 일치 0건**(수치 일치와 조건 일치는 별개). 상세는 `f1-overlap-15-recheck.json`.

## 7. F1 신규 정확 일치 교차 비교쌍

- **18개** (목표 ≥15): gpt 11, muse 7
- 비교키 9요소(양쪽 null 포함)가 모두 같고, 기존 main에 이미 양 팀 키가 있던 쌍은 제외했다.
- 값 비교: numeric_match 13 · pickle 값만 확인 2 · 양쪽 null(미확인) 3
- 값이 한쪽 이상 확인된 쌍 = **15개** (numeric_match 13 + pickle_value_only 2) — 이 기준으로도 목표 15개 충족. 양쪽 null 3개(ckk 처방증명서: Pickle은 '발급 안 함' 확인, Muse은 null)는 키는 정확히 일치하나 값 미확인 쌍으로 분류.

| pair | clinicId | fieldName | dose | pens | dur | svc | pickup | counterpart | value 비교 |
|---|---|---|---|---:|---:|---|---|---|---|
| PBL-BST-20261229-PAIR-01 | `ckk_online` | price.7.5mg.12pens | 7.5mg | 12 | 3 | online | cold_delivery | gpt `gpt12x-001` | numeric_match |
| PBL-BST-20261229-PAIR-02 | `ckk_online` | price.10mg.12pens | 10mg | 12 | 3 | online | cold_delivery | gpt `gpt12x-002` | numeric_match |
| PBL-BST-20261229-PAIR-03 | `marugoto_beauty` | price.7.5mg.12pens | 7.5mg | 12 | 3 | online_or_clinic | delivery | gpt `gpt12x-011` | numeric_match |
| PBL-BST-20261229-PAIR-04 | `marugoto_beauty` | price.10mg.12pens | 10mg | 12 | 3 | online_or_clinic | delivery | gpt `gpt12x-012` | numeric_match |
| PBL-BST-20261229-PAIR-05 | `lpc_tenjin` | price.7.5mg.4pens | 7.5mg | 4 | None | clinic | unknown | gpt `gpt12x-006` | numeric_match |
| PBL-BST-20261229-PAIR-06 | `lpc_tenjin` | price.10mg.4pens | 10mg | 4 | None | clinic | unknown | gpt `gpt12x-007` | numeric_match |
| PBL-BST-20261229-PAIR-07 | `baba_totalcare` | price.7.5mg.2pens | 7.5mg | 2 | 0 | in_person | clinic_pickup | gpt `gpt12x-009` | numeric_match |
| PBL-BST-20261229-PAIR-08 | `baba_totalcare` | stock.10mg_plus | 10mg+ | None | None | None | None | gpt `gpt12x-010` | numeric_match |
| PBL-BST-20261229-PAIR-09 | `koyomi_clinic` | visitor.maxPrescriptionMonths | None | None | None | online | None | gpt `gpt12x-003` | numeric_match |
| PBL-BST-20261229-PAIR-10 | `koyomi_clinic` | orders.newOrders | all | None | None | None | None | gpt `gpt12x-004` | numeric_match |
| PBL-BST-20261229-PAIR-11 | `koyomi_clinic` | pickup.tsushimaDelivery | None | None | None | None | delivery | gpt `gpt12x-005` | numeric_match |
| PBL-BST-20261229-PAIR-12 | `lpc_tenjin` | fee.certificate | 7.5mg | 12 | 3 | None | None | muse `muse-2026-12-28-0930-lpc_tenjin-planA#certificateYen` | numeric_match |
| PBL-BST-20261229-PAIR-13 | `lpc_tenjin` | fee.certificate | 10mg | 12 | 3 | None | None | muse `muse-2026-12-28-0930-lpc_tenjin-planB#certificateYen` | numeric_match |
| PBL-BST-20261229-PAIR-14 | `ckk_online` | fee.certificate | 7.5mg | 12 | 3 | None | None | muse `muse-2026-12-28-0930-ckk_online-planA#certificateYen` | both_null_unverified |
| PBL-BST-20261229-PAIR-15 | `ckk_online` | fee.certificate | 10mg | 12 | 3 | None | None | muse `muse-2026-12-28-0930-ckk_online-planB#certificateYen` | both_null_unverified |
| PBL-BST-20261229-PAIR-16 | `ckk_online` | fee.certificate | mixedC | 12 | 3 | None | None | muse `muse-2026-12-28-0930-ckk_online-planC#certificateYen` | both_null_unverified |
| PBL-BST-20261229-PAIR-17 | `mill_clinic_osaka` | fee.certificate | 7.5mg | 12 | 3 | None | None | muse `muse-2026-12-28-0930-mill_clinic_osaka-planA#certificateYen` | pickle_value_only |
| PBL-BST-20261229-PAIR-18 | `mill_clinic_osaka` | fee.certificate | mixedC | 12 | 3 | None | None | muse `muse-2026-12-28-0930-mill_clinic_osaka-planC#certificateYen` | pickle_value_only |

## 8. F4 병원 가격 단계 20건

- 약값 10건 + 진료·필수 수수료 10건. 전건 공개 가격 페이지의 **게시 가격(advertisedPrice)** 만 기록했다.
- **checkoutPrice 0건 · finalPrice 0건 · actualExpense 0건**: 결제 전 화면은 예약·로그인·결제 진행이 필요해 확인하지 않았고 추정하지 않았다.
- `stage`: 공식 가격 페이지(`official_price_page`), `stageStatus`: `official_published`(또는 `derived_from_official`), `rankingEligible=false`.

| id | category | clinicId | 상품·서비스 | advertisedPrice |
|---|---|---|---|---:|
| PBL-BST-20261229-F4-0001 | clinic_medicine | `ckk_online` | 병원 약값 — CKKオンラインクリニック · 시나리오 A(7.5mg 3개월·12펜) | 64,500엔 |
| PBL-BST-20261229-F4-0002 | clinic_medicine | `marugoto_beauty` | 병원 약값 — まるごとビューティー (医療法人カナタ) · 시나리오 A(7.5mg 3개월·12펜) | 70,500엔 |
| PBL-BST-20261229-F4-0003 | clinic_medicine | `mill_clinic_osaka` | 병원 약값 — MIL CLINIC OSAKA · 시나리오 A(7.5mg 3개월·12펜) | 88,000엔 |
| PBL-BST-20261229-F4-0004 | clinic_medicine | `koyomi_clinic` | 병원 약값 — こよみクリニック · 시나리오 A(7.5mg 3개월·12펜) | 79,500엔 |
| PBL-BST-20261229-F4-0005 | clinic_medicine | `online_kabukuri` | 병원 약값 — カブクリ (KABUKURI) · 시나리오 A(7.5mg 3개월·12펜) | 89,880엔 |
| PBL-BST-20261229-F4-0006 | clinic_medicine | `auravita` | 병원 약값 — Auravita (あしたのクリニック 제휴) · 시나리오 A(7.5mg 3개월·12펜) | 82,500엔 |
| PBL-BST-20261229-F4-0007 | clinic_medicine | `kireipas_online` | 병원 약값 — キレイパスオンラインクリニック · 시나리오 A(7.5mg 3개월·12펜) | 138,470엔 |
| PBL-BST-20261229-F4-0008 | clinic_medicine | `muse_tokyofit` | 병원 약값 — 东京fit/スキンラブ 高田马场 (TOKYOFIT) · 시나리오 A(7.5mg 3개월·12펜) | 110,400엔 |
| PBL-BST-20261229-F4-0009 | clinic_medicine | `iwate_kitakami_ekimae` | 병원 약값 — きたかみ駅前内科クリニック · 시나리오 A(7.5mg 3개월·12펜) | 109,800엔 |
| PBL-BST-20261229-F4-0010 | clinic_medicine | `no_name_beauty` | 병원 약값 — No Name Beauty (のなめ) · 시나리오 A(7.5mg 3개월·12펜) | 78,500엔 |
| PBL-BST-20261229-F4-0011 | clinic_fee | `baba_totalcare` | 병원 진찰료 — ババ トータルケア クリニック · 초진 진찰료 2,200엔(재진 1,100엔) | 2,200엔 |
| PBL-BST-20261229-F4-0012 | clinic_fee | `lpc_tenjin` | 병원 진찰료 — ラピスクリニック天神 (LPC) · 해외 거주자 초진료 4,000엔(국내 거주 2,000엔, 재진 무료) | 4,000엔 |
| PBL-BST-20261229-F4-0013 | clinic_fee | `kyoto_ginza_biyo` | 병원 진찰료 — 銀座美容クリニック 京都院 · 기본 진찰료 초진 3,300엔(재진 2,200엔; 연간 정기 시 진찰료 무료) | 3,300엔 |
| PBL-BST-20261229-F4-0014 | clinic_fee | `muse_okinawa_skincare` | 병원 진찰료 — おきなわスキンケアクリニック · 초진 1,100엔(재진 550엔; 외국인 초진 2,200엔) | 1,100엔 |
| PBL-BST-20261229-F4-0015 | clinic_fee | `muse_kajiyama_kyoto` | 병원 진찰료 — かじやま内科クリニック (梶山内科) · 초진 2,200엔(재진 1,100엔; 처방 시 무료) | 2,200엔 |
| PBL-BST-20261229-F4-0016 | clinic_fee | `dmm_online` | 병원 진찰료 — Mオンラインクリニック (DMMオンラインクリニック) · 진찰료 0엔(초진·재진 무료) | 0엔 |
| PBL-BST-20261229-F4-0017 | clinic_fee | `slim_clinic` | 병원 처방 증명서 — スリムクリニック (AND美容外科) · 처방 증명서 3,300엔(희망 시·선택, 영문 가능) | 3,300엔 |
| PBL-BST-20261229-F4-0018 | clinic_fee | `muse_tokyofit` | 병원 처방 증명서 — 东京fit/スキンラブ 高田马场 (TOKYOFIT) · 처방 증명서(의약품 휴대 증명서·한·영) 4,000엔(선택) | 4,000엔 |
| PBL-BST-20261229-F4-0019 | clinic_fee | `ecru_clinic_kyoto` | 병원 처방 증명서 — エクリュクリニック (Ecru Clinic Kyoto) · 영문 의료 증명서 3,300엔(선택, 당일 발급·여권 지참) | 3,300엔 |
| PBL-BST-20261229-F4-0020 | clinic_fee | `ckk_online` | 병원 냉장배송비 — CKKオンラインクリニック · 마운자로 냉장배송 2,000엔(4개월분 이상 4,000엔; 홋카이도·오키나와·섬 3,500엔) | 2,000엔 |

## 9. 미확인·충돌

- **UNC-01** [value_conflict] 키레이패스 온라인 A/B 약값: 기존 Pickle 백필 91,400/116,000 vs 공식 페이지 138,470/163,310(単発 12본)·120,410/142,010(정기 12본)
- **UNC-02** [value_conflict] こよみ 클리닉 가격 인하·가격 단위: 기존 81,500/123,500/145,000 → 공식 게시 3개월 단일 용량 79,500/121,500/151,500(12.5mg) 및 1개월(4펜) 27,000/41,000/51,000 — 혼합 C ¥143,000은 공식 패키지가 아닌 산술 계산값
- **UNC-03** [policy_scope_conflict] こよみ 클리닉 해외 도항 환자 처방 최대 1개월(4펜) 제한 ↔ 3개월 12펜 시나리오(A/B/C) — A/B/C 모두 visitorEligibilityStatus=ineligible
- **UNC-04** [derived_component_conflict] 카부쿠리 C(혼합) 금액: 기존 141,840(=10mg 4본 42,280 + 12.5mg 4본 49,780×2) vs 공식 8본 가격 사용 시 133,960(42,280+91,680)
- **UNC-05** [derived_component_conflict] 기타카미 C 금액: 기존 169,400(12.5mg 1개월 59,800×2 + 49,800) vs 공식 2개월 8본 117,600 사용 시 167,400
- **UNC-06** [derived_component_conflict] 도쿄핏 C 금액: 기존 143,400(=12.5mg 3개월 가격) vs 혼합 C(10mg 1개월 42,800 + 12.5mg 1개월 47,800×2) = 138,400
- **UNC-07** [derived_component_conflict] 멀벨 C 금액: 기존 208,560(=12.5mg 12본 가격) vs 혼합 C = 10mg 4본 51,920 + 12.5mg 8본 142,560 = 194,480
- **UNC-08** [value_conflict] DMM 온라인 A/B: 기존 91,450/116,050 vs 공식 4펜 단회 29,800/38,500 × 3 = 89,400/115,500(산술 참고값 derived_4pen_x3) — 공식 12펜 패키지·신규 구매 가능 가격 아님
- **UNC-09** [value_conflict] 미라이 메디컬 A: 기존 94,950 vs 공식 원내처방 1본 7,500×12 = 90,000
- **UNC-10** [alias_duplicate] 중복 의심 provider: muse_terase_nagoya(테라세 나야바시) ↔ aichi_terrace_nayabashi(테라세 나야바시)
- **UNC-11** [value_conflict] 교토 긴자 미용클리닉 진찰료: 기존 F1 fee.consultation=0(pickle_record) vs 공식 기본 진찰료 初診 3,300엔/再診 2,200엔
- **UNC-12** [visitor_policy_unverified] 카부쿠리 방문객 자격: 2026-12-12 해외 비거주자 처방 불가 공지 ↔ 2026-12-24 처방 재개 공지
- **UNC-13** [unverified_price] 그날 클리닉: 공식 홈·/price/에서 마운자로 가격표 미노출 → A/B/C 약값 미확인
- **UNC-14** [unverified_fee] UB클리닉 온라인 진찰료 불명확 — 공식 PDF에 진찰료 항목 없음(사무수수료 3,300/5,500엔 별도)
- **UNC-15** [scope_conflict] 大美会 3개 지점 공통 페이지: 7.5mg 이상은 オンライン 가격만 게시(来院 가격 없음)
- **UNC-16** [branch_scope] 슬림클리닉 지점(나고야·오사카) 가격 동일 여부 — 본원 공통 월 RATE만 게시
- **UNC-17** [derived_only] 베르베레·다키모토·테라세·오키나와 등은 4본/1본/1박스 단가만 게시 → 12펜 가격은 산술 환산(derived)
- **UNC-18** [checkout_unobserved] F4 20건 전부 checkoutPrice 미확인(공개 페이지에 결제 전 화면 미노출, 로그인·예약·결제 금지)
- **UNC-19** [alias_possible] 도쿄핏(tokyofit)과 스킨랩 클리닉 도쿄(skinlab_tokyo)의 관계 — 도쿄핏 페이지는 '고탄다 클리닉(스킨랩 클리닉 고탄다)'을 진료 병원으로 표기
- **UNC-20** [missing_12_5mg] 12.5mg 가격 미게시 병원 다수 → C 시나리오 미확인 유지

## 10. 검증·품질

- 모든 JSON 파싱 PASS, 파일 < 1 MiB. 각 레코드 금액은 정수(엔)·미확인은 null (0원 대체 없음).
- `checkedAt`은 실제 curl 확인 시각(`+09:00`)만 사용. `generatedAt`을 확인 시각으로 쓰지 않음.
- 다른 팀(Muse·GPT) 값·출처·checkedAt을 복사하지 않음. 교차 비교쌍의 counterpart 정보는 참조용으로만 병기.
- 개인정보(실명·예약번호·카드·실제 지출·거주지) 0건 · 조사 대상국은 일본 단독(타국 데이터 0건) · 제외 대상 도구 언급 0건.
- 기존 main 데이터·앱·APK 무수정(append-only 새 폴더만 추가).
- v1.1 보완: `scenarioStatus=complete` **0건**, 필수 gap↔상태 모순 0건, note↔상태 일치 90/90, `clinicPriceStatus` 산식 일치 90/90.
- v1.1 보완: 모든 JSON 파싱 PASS, `manifest.json` 파일 수·bytes·recordCount·SHA-256·totalBytes 재계산 일치, 전 파일 1 MiB 미만, push 후 raw.githubusercontent.com 전 파일 SHA-256 일치.
- v1.1 보완: 개인정보(실명·예약번호·카드·실제 지출·동/구명)·타국 데이터·제외 도구 언급 0건 스캔 PASS. force push 없음, 새 PR 없음, PR #57 병합 없음.

## 11. 파일

아래 `manifest.json` 참조 (파일명·바이트·레코드 수·SHA-256). v1.1 보완 이력은 `change-records.json` 참조.
