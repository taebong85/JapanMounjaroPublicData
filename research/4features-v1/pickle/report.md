# [Pickle] JapanMounjaro 프로젝트 — 4대 기능 v1.0 독립 조사 보고서

- 지시문: 「JapanMounjaro 프로젝트 — 4대 기능 확장 조사 지침 v1.0 (2026-12-28)」
- 조사팀: **Pickle 독립 조사팀** (Muse·GPT 데이터 복사 없음 · **Gemini 제외** · **일본 단독, 중국 데이터 0건**)
- 조사 기간: **2027-02-15 ~ 2027-03-03** · **1인** · 서울 출발(김포·인천), 부산 출발 항공·선박
- 작업 시각: 2026-12-28 08:11 ~ 08:33:30 KST (`+09:00`)
- 기준 main: `8f9a7d5fb5ac454e62a262e70796aa43a6c0baf0` (Muse 08:08 즉시 체크, 08:22 KST) — 작업 시작 시점은 `973ecb0`이었고 그 사이 main 변경은 Muse history·`data/manifest.json` 뿐(Pickle·clinics·transport 데이터 변화 없음). 데이터 기준선 973ecb0, 브랜치 base 8f9a7d5.
- 작업 브랜치: `pickle/4features-v1-2026-12-28` · 제출 namespace: `research/4features-v1/pickle/`
- **격리**: 기존 `data/`·`data/manifest.json`·`japan-mounjaro-public-sync.json`·앱·APK·정기조사 파일 **변경 0줄** (신규 경로에만 생성)
- **개인정보**: 개인정보·실제 지출·영수증·예약번호·카드/인증정보 **0건**. 로그인·예약·결제·구매 시도 없음. 로컬 전용 실제 결제 스키마는 제안(설계)만.

## 0. 한눈에 보기

| 기능 | 산출물 | 규모 | 핵심 수치 |
|---|---|---|---|
| ① AI 조사 결과 대조 센터 | `cross-check-records.json` + `cross-check-records/part-01~02.json` | 218곳 × 24필드 = **5232건** | single_source 1144 · unverified 3607 · not_checked 480 · conflicting 1 |
| ② 총비용 미확인 항목 해결 센터 | `cost-gaps.json` + `cost-gaps/part-01~05.json` + `cost-gaps/scenario-summaries.json` | 218곳 × 3시나리오 × 11항목 = **7194건** + 요약 **654건** | unpriced 453 · partial 201 · complete 0 |
| ③ 일본 원정 실행 가능성 자동 판정 | `trip-feasibility.json` | 코리도어 **31** · 병원 시나리오 **436** (218×2) | pending 314 · conditional 98 · infeasible 22 · feasible 2 |
| ④ 공개 가격과 실제 결제 가격 검증 | `price-verification.json` | **414건** (항공 31·선박 7·숙박 15·병원약값 201·진찰/증명서 160) | `finalPrice` 전건 **null** (실제 결제 확인 0건) |

함께 제출: `report.md`(이 문서) · `unverified-and-conflicts.md` · `recommended-schemas.json` · `sources.json` · `manifest.json`.

**주요 발견 요약**

1. 218곳의 24개 대조 필드 중 Pickle 근거로 값이 확인된 레코드는 1144건(single_source)이고, 3607건은 공식 근거 미확인(unverified), 480건은 미조사(not_checked), 1건은 근거 충돌(conflicting — 슬림클리닉 처방증명서 필수 여부)이다. Muse·GPT 레코드가 아직 없으므로 `consistent` 판정은 0건이다.
2. 시나리오 약값(12펜 기준)이 확인된 곳은 **A(7.5mg) 97곳·B(10mg) 72곳·C(10mg 4펜+12.5mg 8펜) 32곳**이며, 이 중 공식 12펜 패키지 게시가가 아니라 **4펜 공식가×3 등 산술 환산(derived)이 대부분**이다. 단위(1·4·12펜)를 전부 분리하고 `evidenceType`으로 공식/파생/기록을 구분했다.
3. 11개 비용 항목을 218곳×3시나리오에 점검한 결과 **완전 총액 산정 가능(`complete`) 시나리오는 0건**이다. `unpriced` 453건(약값 자체 미확인), `partial` 201건이며, 미확인 상위 항목은 필수 진료·처방 수수료(654건 전부)·병원 세부 이동비(639건)·증명서(573건)이다.
4. 실행 가능성 판정은 대부분 `pending`(314/436)이다 — 3/3 검색 목록가만 있고 귀국편 시각·운항 요일이 없는 항공이 대부분이기 때문이다. 시간표까지 갖춘 **인천↔간사이 3/3 당일치기**는 산술 가능(`arithmeticFeasible=true`)으로 계산됐고, 진료시간·외국인 가능이 확인된 **슬림클리닉만 `feasible`**(단, `actuallyBookable=unverified`)이다. 비거주 여행객 처방 불가·폐원 등 **11곳은 `infeasible`**이다.
5. 2026-12-28 08:17~08:19 KST에 공식 페이지 24곳을 직접 재확인했다(HTTP 200 23곳, 부관훼리 1곳 접속 실패). 가격·정책 변동은 없었고, **이전 Pickle 기록이 없던 池袋東口まめクリニック(beans_ikebukuro)의 공식 가격(4펜 7.5mg ¥38,000, 진찰료 0원, 증명서 ¥10,000)을 신규 확인**했다. 고려훼리 2월 휴항(2/13·2/20), 팬스타 도크(2/11~3/2, 3/3 재개)도 재확인했다.

## 1. 조사 방법과 독립성

- **대상**: main의 최신 218개 병원 = `data/clinics/part-01~03.json` 116곳 + `data/archive/unpriced-clinics-full/part-01~02.json` 102곳. id 집합이 정확히 218개·중복 0임을 검증했다.
- **Pickle 독립 조사 원칙**: 각 병원의 `provenance.pickleClinic`·`pickle-history/clinics`·`pickleVerification`·`pickleEligibilityUpdate`·Pickle 총비용 백필(`costBreakdown`) 등 **Pickle이 직접 작성한 필드만** 근거로 사용했다. Muse가 `sourceAgent`인 25곳·GPT 2곳의 가격·정책은 복사하지 않았고(해당 병원은 미확인/미조사로 남김), 그 병원의 Muse 유래 `medicineAndConsultation.amountByScenario`도 fallback에서 제외했다.
- **새 조사**: 2026-12-28 08:17~08:19 KST에 공식 사이트 24개 URL을 curl로 직접 내려받아 가격·정책·공지 문구를 확인(fresh_checks_2026-12-28.json). 기존 기록과 대조해 변동이 없으면 기존 값 유지, 새 사실(beans 가격, 고려훼리·팬스타 일정)은 새 checkedAt으로 기록.
- **로그인·예약·결제 없음**: 항공·선박·숙박은 검색 목록/공식 운임표만 읽었고 `finalPrice`는 전건 null.
- **시각 정책**: 모든 `checkedAt`은 실제 확인 시각(`+09:00`). 확인하지 않은 항목은 null. `generatedAt`을 확인 시각으로 대체하지 않았다.

## 2. 기능 ① AI 조사 결과 대조 센터 (`cross-check-records.json`)

### 2.1 구성
- `cross-check-records.json` : 판정 규칙·필드 카탈로그·요약·분할 인덱스
- `cross-check-records/part-01.json`(860054 bytes, 2526건) · `part-02.json`(841531 bytes, 2706건)
- 레코드 필수 필드 11개: `clinicId`, `sourceAgent`(="pickle"), `checkedAt`, `fieldName`, `observedValue`, `currency`, `evidenceStatus`, `sourceUrl`, `evidenceType`, `notes`, `previousValue` — 전 레코드 존재(검증 PASS).

### 2.2 항목(24필드)과 판정 기준
- **가격 10필드**: `price.7.5mg.1pen|4pens|12pens`, `price.10mg.1pen|4pens|12pens`, `price.12.5mg.1pen|4pens|12pens`, `price.C.mixed12pens`(10mg 4펜+12.5mg 8펜)
- **조건·수수료 14필드**: `visitor.foreignPatientAccepted`, `visitor.nonResidentPrescription`, `visitor.koreanSupport`, `visitor.maxPrescriptionMonths`, `visitor.twelvePensAvailable`, `stock.status`, `booking.method`, `booking.hours`, `pickup.sameDayPickup`, `pickup.hotelDelivery`, `pickup.shipping`, `fee.consultation`, `fee.certificate`, `fee.additional`
- **판정 기준(지침 그대로)**: `consistent`(세 팀 일치) / `conflicting`(값·조건 상이 또는 내부 근거 충돌) / `single_source`(한 팀만 확인) / `unverified`(공식 근거 없음) / `not_checked`(미조사). 현재는 Pickle 단독 제출이므로 확인값=`single_source`, 공식 근거 없음=`unverified`, 미조사=`not_checked`.
- **단위 엄격 구분**: 1펜·4펜·12펜을 `fieldName`으로 분리. `evidenceType`이 `official_page`(공식 게시) / `derived_arithmetic`(공식 단가의 산술 환산, 예: 4펜×3) / `pickle_record`(이전 Pickle 조사 기록) / `pickle_cost_backfill` / `official_notice` / `official_site`을 구분한다.

### 2.3 수치

| evidenceStatus | 건수 |
|---|---:|
| single_source | 1144 |
| unverified | 3607 |
| not_checked | 480 |
| conflicting | 1 |
| consistent | 0 |

| 가격 필드 | 값 있음(건) | 공식 게시 | 산술 파생 | Pickle 기록·백필 |
|---|---:|---:|---:|---:|
| `price.7.5mg.12pens` | 97 | 3 | 62 | 32 |
| `price.10mg.12pens` | 72 | 2 | 45 | 25 |
| `price.C.mixed12pens` | 32 | 0 | 24 | 8 |
| `price.7.5mg.4pens` | 80 | 8 | 4 | 68 |
| `price.10mg.4pens` | 58 | 5 | 4 | 49 |
| `price.12.5mg.4pens` | 24 | 3 | 2 | 19 |

- `previousValue`가 있는 레코드 18건(슬림·바바·그날·こよみ·히로시마순환기 — changeEvents의 변경 전 값). 나머지는 null(첫 기준선).
- 예시(슬림클리닉): `price.7.5mg.4pens`=32400 official_page(2026-12-27 20:08) · `price.7.5mg.12pens`=97200 derived_arithmetic(4펜×3) · `fee.certificate`=3300 **conflicting**(공식 "모든 분 필수" ↔ 현장 별도 결제 경험).
- 예시(신규 池袋東口まめクリニック 2026-12-28): `price.7.5mg.4pens`=38000 official_page, `price.7.5mg.12pens`=114000 derived, `fee.consultation`=0, `fee.certificate`=10000.

## 3. 기능 ② 총비용 미확인 항목 해결 센터 (`cost-gaps.json`)

### 3.1 구성
- 218곳 × 시나리오 A(7.5mg 3개월·12펜) / B(10mg 3개월·12펜) / C(10mg 1개월 4펜 + 12.5mg 2개월 8펜) × 11개 비용항목 = **7194건**. `cost-gaps/part-01~05.json`(각 <1MiB) + `cost-gaps/scenario-summaries.json`(654건).
- 11개 `costType`: medicine(약값) · consultation(초진·재진) · clinicMandatoryFee(필수 진료·처방 수수료) · certificate(증명서, 필수/선택 구분) · delivery(배송·냉장배송) · localTransfer(병원·수령 장소 추가 이동) · internationalTransport(국제 왕복) · koreaLocalTransport(서울↔공항·항만) · japanLocalTransport(일본 현지) · lodging(숙박) · taxAndPaymentFee(세금·필수 결제 수수료)
- 필수 필드 9개: `amount`, `currency`, `costType`, `priceBasis`, `verificationStatus`, `checkedAt`, `sourceUrl`, `mandatory`, `scenarioId` — 전 항목 존재. 미확인은 `amount: null`(0원 처리 금지), 무료·불필요가 확인된 것만 0 또는 not_applicable.
- 상태: `complete`(모든 필수 항목 확인) / `partial`(약값 확인, 일부 필수 미확인) / `unpriced`(해당 시나리오 약값 미확인). **`complete` 시나리오 0건** — 확정 최저가 순위 산정 불가.
- 증명서는 `mandatory=null`(미확인) 또는 false(선택)로 두고 `excludedFromBaseMinimumUnlessMandatory: true` — 선택 발급 비용은 기본 최저가에서 제외.

### 3.2 수치

| 시나리오 상태 | 건수 |
|---|---:|
| unpriced | 453 |
| partial | 201 |
| complete | 0 |

| 우선순위 | 건수 |
|---|---:|
| high | 562 |
| medium | 65 |
| low | 27 |

| 미확인 상위 costType | 미확인 건수(654 시나리오 중) |
|---|---:|
| `clinicMandatoryFee` | 654 |
| `localTransfer` | 639 |
| `certificate` | 573 |
| `medicine` | 453 |
| `lodging` | 390 |
| `japanLocalTransport` | 318 |
| `internationalTransport` | 255 |
| `consultation` | 246 |
| `koreaLocalTransport` | 135 |
| `taxAndPaymentFee` | 123 |
| `delivery` | 90 |

- 시나리오 A 기준: unpriced 121곳, partial 97곳, 우선순위 high 178·medium 28·low 12.
- 102곳(전 용량 가격 미확인)은 3개 시나리오 모두 `unpriced`. 주요 116곳 중에서도 C(12.5mg 포함)는 대부분 `unpriced`다(12.5mg 가격 게시가 드묾).
- 예시(슬림클리닉 A): medicine 97,200(derived 4펜×3) · consultation 0(official) · certificate 3,300(official, policyStatus=conflicting) · internationalTransport 268,200(listing_observed) · koreaLocal 12,600 · japanLocal 1,940 · lodging 0(당일치기 not_applicable) · delivery not_applicable(대면) · taxAndPaymentFee included · clinicMandatoryFee·localTransfer unverified → **partial**, priority low.

## 4. 기능 ③ 일본 원정 실행 가능성 자동 판정 (`trip-feasibility.json`)

### 4.1 구성과 판정 규칙
- `corridors` 31개(검색 목록 기준 항공·선박 코리도어)와 `clinicScenarios` 436개(218곳 × 0박 day_trip / 1박 1_night).
- 구간(`segments`) 필수 필드: `origin`, `destination`, `transportMode`, `departureTime`, `arrivalTime`, `travelDuration`, `transferCount`, `fare`, `currency`, `operatingDays`, `scheduleSource`, `checkedAt`, `sourceUrl`, `verificationStatus`.
- 판정: `feasible`(산술 가능 + 필요 조건 확인) / `conditional`(산술 가능하나 일부 미확인·가정) / `pending`(시간표·소요 미확인으로 판정 보류) / `infeasible`(운항 중단·시간 부족·병원 제외).
- **산술 vs 예약 분리**: `arithmeticFeasible`(시각·가정으로 계산)과 `actuallyBookable`(전건 `unverified` — 예약·결제 미시도)을 별도 필드로 분리.
- **가정(assumptions에 명시)**: 입국심사·수하물 45분, 귀국편 탑승 전 여유 120분, 진료·수령 60분, 공항→도심 후 도보·대기 10분. 공항→도심 소요는 12개 게이트웨이(Pickle 경로 기록)는 `pickle_route`, 나머지(FUK·NRT·YGJ 등 15개)는 `assumption`으로 표시.

### 4.2 수치

| 병원 시나리오 판정 | day_trip(0박) | 1_night(1박) |
|---|---:|---:|
| feasible | 1 | 1 |
| conditional | 3 | 95 |
| pending | 203 | 111 |
| infeasible | 11 | 11 |

| 코리도어(31) | 건수 |
|---|---:|
| ferry / 2_night / conditional | 1 |
| ferry / day_trip / pending | 1 |
| ferry / overnight_ferry / conditional | 3 |
| ferry / overnight_ferry / infeasible | 1 |
| ferry / unavailable / infeasible | 1 |
| flight / 1_night / conditional | 7 |
| flight / 1_night / pending | 7 |
| flight / day_trip / conditional | 1 |
| flight / day_trip / pending | 9 |

- **당일치기 판정이 가능한 곳은 4곳뿐**: 슬림클리닉 `feasible`(인천 07:30→간사이 09:15, 라피트 40분, 10:50 전후 도착 → 11:50 진료 종료, 귀국 18:00편까지 충분), aichi_east_ekimae_chain·ecru_clinic_kyoto·misel_umeda `conditional`(외국인 가능 여부 미확인 또는 공항→도심 가정).
- **infeasible 11곳**(0박·1박 모두): goto_clinic·hiroshima_junkanki·korea_minyoung_ginza·levios_shinsaibashi·mbd_clinic·mill_clinic_osaka·mm_clinic·modena_tenjin·muse_hiroshima_junkanki·private_skin_umeda·tokyo_silk (비거주 여행객 처방 불가 공지·폐원 등).
- **pending 이유**: (a) 검색 목록에 귀국편 출발 시각이 없음(항공 day_trip 대부분), (b) 1박 코리도어가 없는 게이트웨이(NRT·SDJ·HIJ 등), (c) 병원 진료시간 미확인, (d) 공항→도심 소요 미확인.
- **선박**: 부산↔하카타 고려훼리(2/16→17, ₩372,510, `conditional`) — 2월 부산 출항 휴항 2/13·2/20, 하카타 출항 2/14·2/21(2026-12-28 공식 확인). 부산↔시모노세키 부관훼리(₩309,812 / 얼리버드 ₩156,000, `conditional`). 부산↔오사카 팬스타는 도크(2/11~3/2, 3/3 재개)로 **infeasible**. 부산↔쓰시마는 왕복 운임 미확인 `pending`(대면 처방 클리닉도 미확인). JR비틀(하카타)은 운항 중단 `infeasible`. 동해↔사카이미나토 2박 `conditional`.
- **온라인 전용 19곳**: day_trip `pending`(당일 수령 불가·수령 도시 미확인), 1_night `conditional`(배송 소요일 1~6일로 1박 부족 가능).
- 게이트웨이별 병원 수: KIX 28 · NRT 39 · SDJ 13 · YGJ 11 · OKA 10 · NGO 9 · HIJ 9 · CTS 9 · OKJ 9 · FUK 6 · KOJ 6 · TAK 5 · KMJ 5 · MYJ 4 · KMQ 4 · NGS 4 · KIJ 4 · OIT 4 · FSZ 4 · AOJ 3 · KMI 3 · TKS 3 · HNA 5 · SHIMONOSEKI-PORT 2 · ONLINE 19.

## 5. 기능 ④ 공개 가격과 실제 결제 가격 검증 (`price-verification.json`)

- **414건**: 항공 31(검색 목록·프로모션·과거 기록) · 선박 7 · 숙박 15(호텔·날짜 중복 제거, 15개 고유 조합) · 병원 약값 201(A/B/C) · 병원 진찰료·증명서 160.
- 필수 필드: `productOrService`, `listedPrice`, `finalPrice`(전건 null), `currency`, `baggageIncluded`, `mandatoryFees`, `taxIncluded`, `bookingStage`, `checkedAt`, `sourceUrl`, `verificationStatus`.
- 분류: `verificationStatus` = listing_observed 32 · official_published 5 · official_listed 43 · official_listed_conflicting 1 · derived_from_official 131 · pickle_recorded 186 · promo_advertised 7 · historical 9.
- **검색 목록가 예시**: ICN↔NGO 3/3 ₩249,200 · ICN↔KIX 3/2→3/3 1박 ₩267,700 · ICN↔KIX 3/3 당일치기 ₩271,500 · GMP↔KIX 3/3 ₩363,200 · ICN↔FUK 3/3 ₩293,500 — 모두 `bookingStage=search_listing_only`, `finalPrice=null`.
- **선박 공시가**: 고려훼리 부산↔하카타 왕복 ₩372,510(TAX ₩72,510 별도) · 부관훼리 ₩309,812 / 얼리버드 ₩156,000 · 동해↔사카이미나토 ₩322,620.
- **숙박 목록가**: 15곳 ₩35,830~₩225,819 (2027-02-17~18 1인1실 검색 목록가, 세금 포함 표기, `finalPrice=null`).
- **프로모션 분리**: 에어서울·에어부산·이스타·대한항공·트리니티·제주항공 프로모션은 `promo_advertised`(가격 null 가능)로 별도 유지.
- **로컬 전용 실제 결제 입력 스키마 + 차이 계산 규칙**을 `localOnlyActualPaymentProposal`에 포함(같은 내용이 `recommended-schemas.json`의 `feature4LocalOnlyActualPayment`에도 있음): 앱 로컬 저장 전용, `publicExportAllowed:false`, 카드번호·영수증·예약번호 비저장, `diffAmount = actualPaidAmount − baselineTotal`, 통화 다르면 환율·기준일 기록, 조건 불일치 시 `comparisonValid=false`+`mismatchedConditions[]`, `listedPrice=null`이면 `no_baseline`(0으로 계산 금지).

## 6. 2026-12-28 당일 독립 재확인 (fresh checks)

- 08:17~08:19 KST에 공식 페이지 24개 URL을 직접 요청 — **HTTP 200 23건**, 접속 실패 1건(부관훼리 HTTP 000).
- **환율**: 100엔 = **826.79원** (한국수출입은행 고시일 2026-12-24, 1KOOK 2026-12-28 08:00:59 조회 — 12/24 이후 새 고시 없음).
- **신규 확인**: 池袋東口まめクリニック(beans) — 4펜 2.5mg ¥13,800·5mg ¥25,800·7.5mg ¥38,000(세금·진찰 포함), 진찰료 0원, Medication certificate ¥10,000, 7.5mg 초과는 두 펜 조합 처방. 이전 Pickle 기록 0건이던 병원의 첫 공식 확인(2026-12-28 08:18).
- **변동 없음 확인**: 슬림(증명서 ¥3,300 "필수" 표기 유지·2월 예약 미오픈 DAYS=2027-01-31) · 그날 · 바바(2본 7.5mg ¥12,000·10mg ¥15,000·12.5mg ¥18,000, 초진 ¥2,200·재진 ¥1,100; 10mg 이상 안내 불일치 유지) · CKK(7.5mg 3개월 ¥64,500·10mg ¥82,500·12.5mg ¥99,000, 쿨배송 ¥2,000) · こよみ(해외 1개월/4펜 제한) · 마루고토(¥70,500/¥92,500) · 베르베레(¥29,900/¥39,900/¥49,900) · LPC(4본 ¥27,000/¥33,000) · 밀(12펜 ¥88,000/¥118,000/¥157,000) · 에크루(¥100,800/¥115,800; 채혈 ¥3,300↔¥5,500 불일치 유지) · DMM 약관·カブクリ FAQ·たまき青空 공지·倉吉(¥150,000)·たきもと(¥8,000/¥9,500/¥11,000)·BAO(¥15,500/¥24,800/¥32,800).
- **선박 일정 재확인**: 고려훼리 2027-02 부산 출항 휴항 2/13·2/20, 하카타 출항 휴항 2/14·2/21, 야간 2/13·2/20, 4월 정기점검 4/13~4/28. 팬스타 공지(한국어): 도크 2/11~3/2, 3/3 정상 재개. 부관훼리는 접속 실패로 2월 얼리버드·유류할증료 미확인 유지.
- 전체 24건 목록·관찰 내용은 `sources.json`의 `freshChecks2026_12_28` 참조.

## 7. 미확인 및 충돌

- 상세: **`unverified-and-conflicts.md`** (충돌 9건, 데이터 내부 불일치 4+23건, 전역 미확인 12항목, 비용항목 미확인 표, 필드별 분포, 병원별 218행 표, 우선순위 상위 30곳).
- 대표 충돌: ① 슬림 처방증명서 "모든 분 필수 ¥3,300" ↔ 현장 별도 결제 경험 ② 바바 10mg 이상 재고 안내 日↔韓 불일치 ③ 에크루 채혈 ¥3,300(영·한)↔¥5,500(일) ④ 팬스타 도크 종료일 영·한 3/2 ↔ 일 3/3 ⑤ 내부 백필 불일치 4건(kyoto_ginza_biyo C 398,320↔209,400 · niigata_shimura_skin A/B · online_megacli A).
- 미완료·상충으로 남긴 것: Muse·GPT 대조 레코드 부재로 `consistent` 판정 0건 / 218곳 중 대부분은 기존 Pickle 조사 기록(checkedAt 12-18~12-27) 유지이며 2026-12-28 당일 재확인은 23개 URL만 / clinicMandatoryFee 654건 전부 미확인 · localTransfer 639건 · certificate 573건 미확인 / 항공·선박·숙박 finalPrice 전건 null / 실행 가능성 대부분 pending(귀국편 시각·진료시간·운항 요일 부족) / 부관훼리 재확인 불가.

## 8. 권장 스키마와 기존 앱 호환성 (`recommended-schemas.json`)

- 4개 기능 레코드/요약 스키마, 판정 enum, 구간(segment) 스키마, 가격 검증 스키마, 로컬 전용 실제 결제 스키마를 제안.
- **기존 앱 로더·컬렉션 변경 없음**. 신규 컬렉션은 `data/4features/...`로 편입 제안만 해 두었고 상태는 `proposed_pending_coordinator_approval`(총괄 승인 전), 편입 전에는 `research/4features-v1/pickle/` namespace에만 존재.
- 기존 레코드에 새 필수 필드를 요구하지 않고(additive·optional), 실 결제 기록은 `publicExportAllowed:false` 로 공개 데이터와 분리.

## 9. 데이터 무결성 검증

| 검증 | 결과 |
|---|---|
| 제출 파일 수 | 17개 (report.md·manifest.json 포함) |
| 전체 바이트 | 7,351,316 B (report.md 제외 manifest 기준) |
| 최대 파일 | cross-check-records/part-01.json (860,064 B) — 1MiB(1,048,576 B) 미만: **PASS** |
| JSON 파싱 | 전 파일 PASS: True |
| 기능① 필수 11필드 | 전 레코드 PASS: True · 218곳 · recordId 유일: True |
| 기능② 필수 9필드 | 전 항목 PASS: True · 항목 수 7194/7194 · 요약 654 |
| 기능③ 커버리지 | 병원 218곳 · 시나리오 436 · 코리도어 31 |
| 기능④ 필수 11필드 | PASS: True · finalPrice 전건 null: True · 414건 |
| manifest SHA-256 재검증 | PASS: True |
| 개인정보/중국/Gemini/실제 지출/영수증/예약번호 | 0건 (규칙 서술 문구만 존재, 데이터 0건) |
| 기존 data/·manifest.json 변경 | 0줄 (신규 경로만 생성) |

`manifest.json`에 파일별 path·bytes·sha256·recordCount, fileCount, totalBytes, maxFileBytes, allFilesUnder1MiB, verification 을 기록했다.

## 10. 다음 단계 제안

- 총괄: 4개 신규 컬렉션 편입 승인 여부와 앱 로더 선택 로드 시점 결정 요청.
- Muse·GPT 제출 후 대조 센터에서 (clinicId, fieldName) 기준 consistent/conflicting 산출 — 현재는 single_source/unverified/not_checked만 존재.
- 우선 보완: clinicMandatoryFee 654건, localTransfer 639건, certificate 573건, 항공 귀국편 시각·운항 요일, 나머지 15개 게이트웨이 공항→도심 공식 소요·운임.
- 다음 정기 실행부터는 이 namespace에 변동분만 append(기존 이력 보존) 예정.

## 11. 제출 파일 목록

| 파일 | bytes | recordCount | sha256(앞 16) |
|---|---:|---:|---|
| `cost-gaps.json` | 4,374 | 0 | `4073c60be006a06e` |
| `cost-gaps/part-01.json` | 819,561 | 1425 | `fdab970eedf570d8` |
| `cost-gaps/part-02.json` | 820,173 | 1458 | `847d09923784ad0e` |
| `cost-gaps/part-03.json` | 819,534 | 1435 | `64619f70518ac112` |
| `cost-gaps/part-04.json` | 820,164 | 1441 | `fd1378ac97927dc3` |
| `cost-gaps/part-05.json` | 803,303 | 1435 | `9897064ec40f58e3` |
| `cost-gaps/scenario-summaries.json` | 396,064 | 654 | `d59b5979ce4a74e8` |
| `cross-check-records.json` | 5,241 | 0 | `36cbd087736c74c7` |
| `cross-check-records/part-01.json` | 860,064 | 2526 | `c37ba6cd3e95e08a` |
| `cross-check-records/part-02.json` | 841,541 | 2706 | `728633d338e8e640` |
| `price-verification.json` | 298,883 | 414 | `51f11c03fd6258e9` |
| `recommended-schemas.json` | 14,159 | 0 | `e4663e4cd20a588c` |
| `report.md` | 23,978 | 0 | `3651cb5cfe456943` |
| `sources.json` | 76,933 | 271 | `da62e41f38ab32a1` |
| `trip-feasibility.json` | 685,892 | 467 | `30efe1e85583b0db` |
| `unverified-and-conflicts.md` | 61,452 | 0 | `540ff68c4335184c` |
| `manifest.json` | (자기 자신 제외) | — | — |

작업 브랜치: `pickle/4features-v1-2026-12-28` (base `main` 8f9a7d5, 데이터 기준선 973ecb0) · PR 본문은 report.md와 동일한 요약.
