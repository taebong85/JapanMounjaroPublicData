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
| ① AI 조사 결과 대조 센터 | `cross-check-records.json` + `cross-check-records/part-01~02.json` | 218곳 × 24필드 = **5232건** | single_source 1166 · unverified 3586 · not_checked 479 · conflicting 1 ※보완 후(v1.1) |
| ② 총비용 미확인 항목 해결 센터 | `cost-gaps.json` + `cost-gaps/part-01~05.json` + `cost-gaps/scenario-summaries.json` | 218곳 × 3시나리오 × 11항목 = **7194건** + 요약 **654건** | unpriced 451 · partial 203 · complete 0 ※보완 후 |
| ③ 일본 원정 실행 가능성 자동 판정 | `trip-feasibility.json` | 코리도어 **31** · 병원 시나리오 **436** (218×2) | pending 316 · conditional 98 · infeasible 20 · feasible 2 ※보완 후(v1.1) |
| ④ 공개 가격과 실제 결제 가격 검증 | `price-verification.json` | **414건** (항공 31·선박 7·숙박 15·병원약값 201·진찰/증명서 160) | `finalPrice` 전건 **null** · `official_published` 10·`derived_from_official` 129·`official_listed` 47·`pickle_recorded` 179 ※보완 후 |

함께 제출: `report.md`(이 문서) · `unverified-and-conflicts.md` · `recommended-schemas.json` · `sources.json` · `manifest.json` · `supplement-2026-12-28/`(2026-12-28 보완 재검증 7파일) · `supplement-2026-12-28-followup/`(2026-12-28 v1.1 후속 보완 2파일: `issue-resolution.json`·`followup-summary.md`).

> ※ 2026-12-28 10:02~10:12 KST **보완 재검증(A~D + 6상태)** 을 반영했다. 위 표는 보완 후 수치다. 1~11절 본문의 세부 표 중 일부는 08:33 최초 제출 시점 값이며, 최신 수치·변경 전후는 **12절**과 `manifest.json`을 기준으로 한다. 이어서 2026-12-28 11:02 KST **v1.1 후속 보완**(①1박 feasible 정정 · ②Shimura 외국인 이용 상태 정렬 · ③MIL 직접 수령/호텔 배송 비용 분리 · ④미해결 5항목 점검)을 반영했고, 변경 전후는 **13절**을 함께 본다.

**주요 발견 요약**

1. 218곳의 24개 대조 필드 중 Pickle 근거로 값이 확인된 레코드는 1166건(single_source)이고, 3586건은 공식 근거 미확인(unverified), 479건은 미조사(not_checked), 1건은 근거 충돌(conflicting — 슬림클리닉 처방증명서 필수 여부)이다. Muse·GPT 레코드가 아직 없으므로 `consistent` 판정은 0건이다.
2. 시나리오 약값(12펜 기준)이 확인된 곳은 **A(7.5mg) 97곳·B(10mg) 72곳·C(10mg 4펜+12.5mg 8펜) 32곳**이며, 이 중 공식 12펜 패키지 게시가가 아니라 **4펜 공식가×3 등 산술 환산(derived)이 대부분**이다. 단위(1·4·12펜)를 전부 분리하고 `evidenceType`으로 공식/파생/기록을 구분했다.
3. 11개 비용 항목을 218곳×3시나리오에 점검한 결과 **완전 총액 산정 가능(`complete`) 시나리오는 0건**이다. `unpriced` 451건(약값 자체 미확인), `partial` 203건이며, 미확인 상위 항목은 필수 진료·처방 수수료(654건 전부)·병원 세부 이동비(639건)·증명서(573건)이다.
4. 실행 가능성 판정은 대부분 `pending`(316/436)이다 — 3/3 검색 목록가만 있고 귀국편 시각·운항 요일이 없는 항공이 대부분이기 때문이다. 시간표까지 갖춘 **인천↔간사이 3/3 당일치기**는 산술 가능(`arithmeticFeasible=true`)으로 계산됐고, 진료시간·외국인 가능이 확인된 **밀(MIL)클리닉·슬림클리닉 2곳만 `feasible`**(단, `actuallyBookable=unverified`)이다. 1박 항공 2건은 귀국편 시각 미확인으로 v1.1에서 `pending`으로 정정했다. 비거주 여행객 처방 불가·폐원 등 **10곳은 `infeasible`**이다.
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
| feasible | 2 | 0 |
| conditional | 3 | 95 |
| pending | 203 | 113 |
| infeasible | 10 | 10 |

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

- **당일치기 판정이 나온 곳은 5곳**: 밀(MIL)클리닉·슬림클리닉 `feasible`(인천 07:30→간사이 09:15, 라피트 40분, 10:50 전후 도착 → 11:50 진료 종료, 귀국 18:00편까지 충분), aichi_east_ekimae_chain·ecru_clinic_kyoto·misel_umeda `conditional`(외국인 가능 여부 미확인 또는 공항→도심 가정).
- **infeasible 10곳**(0박·1박 모두): goto_clinic·hiroshima_junkanki·korea_minyoung_ginza·levios_shinsaibashi·mbd_clinic·mm_clinic·modena_tenjin·muse_hiroshima_junkanki·private_skin_umeda·tokyo_silk (비거주 여행객 처방 불가 공지·폐원 등). **1박은 추가로 mill_clinic_osaka·slim_clinic 2곳이 `feasible`에서 `pending`으로 정정**(귀국편 시각 미확인).
- **pending 이유**: (a) 검색 목록에 귀국편 출발 시각이 없음(항공 day_trip 대부분), (b) 1박 코리도어가 없는 게이트웨이(NRT·SDJ·HIJ 등), (c) 병원 진료시간 미확인, (d) 공항→도심 소요 미확인, (e) 1박 항공의 귀국편 시각 미확인(3/2→3/3 Jin Air 결합 귀국편 등).
- **선박**: 부산↔하카타 고려훼리(2/16→17, ₩372,510, `conditional`) — 2월 부산 출항 휴항 2/13·2/20, 하카타 출항 2/14·2/21(2026-12-28 공식 확인). 부산↔시모노세키 부관훼리(₩309,812 / 얼리버드 ₩156,000, `conditional`). 부산↔오사카 팬스타는 도크(2/11~3/2, 3/3 재개)로 **infeasible**. 부산↔쓰시마는 왕복 운임 미확인 `pending`(대면 처방 클리닉도 미확인). JR비틀(하카타)은 운항 중단 `infeasible`. 동해↔사카이미나토 2박 `conditional`.
- **온라인 전용 19곳**: day_trip `pending`(당일 수령 불가·수령 도시 미확인), 1_night `conditional`(배송 소요일 1~6일로 1박 부족 가능).
- 게이트웨이별 병원 수: KIX 28 · NRT 39 · SDJ 13 · YGJ 11 · OKA 10 · NGO 9 · HIJ 9 · CTS 9 · OKJ 9 · FUK 6 · KOJ 6 · TAK 5 · KMJ 5 · MYJ 4 · KMQ 4 · NGS 4 · KIJ 4 · OIT 4 · FSZ 4 · AOJ 3 · KMI 3 · TKS 3 · HNA 5 · SHIMONOSEKI-PORT 2 · ONLINE 19.

## 5. 기능 ④ 공개 가격과 실제 결제 가격 검증 (`price-verification.json`)

- **414건**: 항공 31(검색 목록·프로모션·과거 기록) · 선박 7 · 숙박 15(호텔·날짜 중복 제거, 15개 고유 조합) · 병원 약값 201(A/B/C) · 병원 진찰료·증명서 160.
- 필수 필드: `productOrService`, `listedPrice`, `finalPrice`(전건 null), `currency`, `baggageIncluded`, `mandatoryFees`, `taxIncluded`, `bookingStage`, `checkedAt`, `sourceUrl`, `verificationStatus`.
- 분류: `verificationStatus` = listing_observed 32 · official_published 10 · official_listed 47 · official_listed_conflicting 1 · derived_from_official 129 · pickle_recorded 179 · promo_advertised 7 · historical 9. (※2026-12-28 보완 후 — 최초 제출 시점은 official_published 5·official_listed 43·derived 131·pickle_recorded 186)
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


## 12. 2026-12-28 보완 재검증 (PR #34 후속 지시 — A~D + 3절 6상태)

- 재확인 시각: **2026-12-28 10:02~10:12 KST** (공식 페이지·FAQ 직접 HTTP 200 확인, 일부 curl HEAD)
- 산출물: `supplement-2026-12-28/change-records.json`(변경 기록 40건: A 30·B 4·C 4·D 1·E 1) · `reverification-summary.json` · `lodging-transfer-recheck.json` · `medicine-price-reverification.json` · `mil-clinic-paths.json` · `slim-certificate-policy.json` · `clinic-availability-status.json`
- 기존 기록 보존: 삭제 0건. 모든 수정에 `previousValue`/`proposedValue`/`reason`/`sourceUrl`/`checkedAt`/`sourceType`/`verificationStatus`/`formula`/`unverifiedNotes`을 남겼다. `data/` 기준 데이터·다른 팀 namespace·앱 로더/화면 변경 0줄.

### 12.1 A. 숙박비 ↔ 병원 왕복 교통비 분리 (전수 스크립트 30곳 중 23곳 혼입)

| 구분 | 건수 | 내용 |
|---|---:|---|
| `lodging.extraTransferYen` 필드 보유(218곳 기준) | **30** | legacy `clinics-001~005.json`(216곳)에서도 30곳 동일 |
| 값 > 0 → `costBreakdown.lodging.amount` ≠ `costTotals.*.lodgingYen` (**혼입 23곳**) | **23** | GPT 교차검증 지적 23건과 정확히 일치 |
| 값 = 0 → 불일치 없음(변경 불필요) | **7** | korea_minyoung_ginza·pertica_ginza·mirai_medical_hakata·muse_hiro_hakata·sapporo_odori_park_mens·sapporo_kisui·muse_odoripark_sapporo |

- 23곳 내역: Tokyo 호텔 몬토레 긴자 ¥420(8곳: aichi_east_ekimae_chain·almond_tokyo·muse_tokyo_players·muse_tokyofit·oshima_shibuya·soma_clinic·tokyo_silk + fast_clinic_omori ¥620) / Fukuoka 컴포트 호텔 하카타 ¥420(baba_totalcare)·¥520(lpc_tenjin·modena_tenjin·muse_nanairo_fukuoka) / Sapporo 삿포로 뷰 호텔 오도리 파크 ¥420(muse_clara_sapporo·sapporo_clara_beauty·sapporo_yushin_naika·sapporo_ssc_beauty)·¥580(sapporo_nishi_naika) / Kagoshima 호텔 우르빅 가고시마 ¥340(kagoshima_mitsui_chuo·kagoshima_ramyu·kagoshima_atoll·kagoshima_femtech·kagoshima_fukumoto·muse_kagoshima_mitsui).
- 검산: 23/23에서 `hotelPriceKrw ÷ 8.2679 = lodging.amount`(반올림)이고 `lodging.amount + extraTransferYen = 기존 costTotals.lodgingYen` 일치.
- **분리 제안(선택 필드, 하위호환)**: `costBreakdown.clinicLocalTransfer`(amount·estimated·assumption)와 `costTotals.A/B/C.clinicLocalTransferYen`. 기존 `lodging.extraTransferYen`은 **삭제하지 않고 호환 alias로 유지**. `costTotals.lodgingYen`은 숙박만으로 분리 제안(기존 합산값 유지 시 로더가 clinicLocalTransferYen을 더하지 않도록 이중 계산 금지 규칙 명시 — `recommended-schemas.json`).
- **추정→공식 승격 금지**: extraTransferYen은 백필 당시 "대중교통·도보 왕복 추정"이며 공식 요금표·경로 확인이 없다 → `verificationStatus: "estimated"` 유지. 연구 namespace `cost-gaps`의 `localTransfer`(A/B/C) 69건 중 66건은 null/unverified → amount=extra·`estimated`로 분리 기록, **kagoshima_mitsui_chuo 3건은 기존 official 0엔(역→병원 도보)을 덮어쓰지 않고 유지 + `clinicLocalTransfer`(estimated) 병기**. `lodging` 69건 note에 순수 숙박비·분리 사실 명시.
- **japanLocalTransport와 중복 없음(23/23)**: JLT는 공항·항만↔도시 중심 왕복(NRT↔도쿄 ¥3,000·FUK↔하카타 ¥520·CTS↔삿포로 ¥2,880·KOJ↔가고시마 ¥3,000)이고 주석에 "최종 도착역→병원 지하철·도보 비용은 별도(미포함)" 명시. pickupTransfer=0(대면 수령)와도 별개.
- 숙박 출처 4개 호텔 URL HTTP 200 재확인(2026-12-28 10:05 KST). 동적 가격 재조회는 하지 않아 목록가(2026-12-24 20:35) 유지.

### 12.2 B. 마운자로 약품 가격 4건 독립 재검증 (공식 가격표 직접 확인)

| # | 병원·시나리오 | 기존 | 보완 후 | 판정 | 공식 근거 |
|---|---|---:|---:|---|---|
| 1 | kyoto_ginza_biyo (銀座美容クリニック京都院) · C (10mg 4펜+12.5mg 8펜) | ¥398,320 | **¥209,400** | `derived`(공식 4본 세트 산술 환산) | kyoto-sclinic.com/price-page/ (dateModified 2026-12-14): 10mg 4本セット ¥59,800 + 12.5mg 4本セット ¥74,800×2 |
| 2 | niigata_shimura_skin (しむら皮膚科) · A (7.5mg 12펜) | ¥171,600 | **¥137,280** | `official`(한국 방문객 전용 12펜 게시가) | shimuraskinclinic.jp/beauty/diet/GLP1KOREA.html: 7.5mg 12펜 ¥137,280(20% 할인·세금 포함) |
| 3 | niigata_shimura_skin · B (10mg 12펜) | ¥224,400 | **¥179,520** | `official`(한국 방문객 전용 12펜 게시가) | 동 페이지: 10mg 12펜 ¥179,520 |
| 4 | online_megacli (メガクリ) · A (7.5mg 12펜) | ¥84,840 | **¥76,870** | `official`(공식 90일 게시가) | megacli.jp/2026/08/mounjaro-drug-price/ (最終更新 2026-12-06): 90日 7.5mg ¥76,870(세금·진찰료 포함, 쿨배송 ¥2,200 별도) |

- 기존 4개 값의 출처 문제: kyoto는 제3자 칼럼(南多摩クリニック 2026-12-18)의 1본 정가×4, shimura A/B·megacli A는 4펜×3 단순 환산이었다. 공식 12본 패키지가 아닌 4펜×3 환산은 `derived`로만 표기하고 공식 12본 패키지로 표시하지 않았다(kyoto A/B/C는 derived 유지; shimura 12펜·megacli 90일은 공식 게시가라 official).
- 같은 공식 페이지에서 확인된 부수 정정: kyoto 1본(通常1本 13,800/16,800/21,800)·4본 세트(49,800/59,800/74,800)·12본 derived(149,400/179,400/224,400) 및 초진료 ¥3,300(기존 0엔 오기), shimura 4펜 ¥57,200/¥74,800·초진 ¥3,300 출처 공식화, megacli 10mg(30日 35,780·90日 91,780)·12.5mg(30日 45,350·90日 120,890)·C 119,360(30日+60日 조합 derived). shimura 일반 일본 가격표(12본 154,440/201,960·送料無料)와 한국 방문객 특별가(137,280/179,520)를 구분 기록.
- 각 건 확인 항목(용량·펜 수·기간·상담료 포함·배송료 포함·세금·일반/방문객 전용·공식 패키지/환산·처방·수령 조건)은 `supplement-2026-12-28/medicine-price-reverification.json`의 `checks`에 기록.
- 반영: `cross-check-records`(kyoto 10필드·shimura 6필드·megacli 9필드), `price-verification.json`(4F4-0128~0130·0162·0163·0181·0290·0305·0313), `cost-gaps` medicine·consultation.

### 12.3 C. MIL 클리닉 (mill_clinic_osaka) 수령 경로 2종 분리 — 공식 방문객 페이지

- 전제 정정: 기존 `trip-feasibility`의 `infeasible`·"비거주 여행객 처방 불가·운영 중단 기록: unavailable"은 pickle-history `latestStatus=unavailable`(예약 가능 여부)을 비거주자 처방 불가로 일반화한 것. 공식 FAQ "일본 비거주 외국인도 처방받을 수 있나요? **네**, 외국인도 의사의 진료 후 처방받으실 수 있습니다." → 2 시나리오 `feasible`(산술 가능·외국인 가능), `actuallyBookable=unverified` 유지.
- **v1.1 정정(2026-12-28 11:02 KST)**: 위 '2 시나리오 feasible' 중 1박(`clinic|mill_clinic_osaka__1_night`)은 참조 코리도어의 2027-03-03 귀국편 시각이 null(검색 목록에 결합 귀국편 편명·시각 미표시)이라 산술 계산 불가 → `pending`·`arithmeticFeasible=null`·`blockers=['귀국편 출발·도착 시각 미확인']`으로 정정. 당일치기(`clinic|mill_clinic_osaka__day_trip`)만 `feasible` 유지. 같은 사유로 `clinic|slim_clinic__1_night`도 `pending` 정정(13절).
- **경로 1 — 방문 진료·당일 수령(클리닉 수령 플랜)**: 사전 온라인 진료 불요 · 웹 예약 필요 · 국적 무관 의사 판단 · **신분증·진단서 불요**(한국어 방문객 페이지) · 재고 있으면 당일 수령 · 평일 원칙 매영업일 입고, 10박스 이상/12.5mg 이상은 방문 전 LINE 사전 문의(예약금 10,000~40,000엔, 취소 시 원칙 전액 취소 수수료), 일요일 오후·공휴일 오후 품절 위험 · 배송비 0 · 진찰료 0 · 4박스 이상 처방증명서 무료 · 12펜(6박스) 7.5mg ¥88,000·10mg ¥118,000·12.5mg ¥157,000·15mg ¥196,000.
- **경로 2 — 출국 전 온라인 진료 후 호텔 배송(호텔 배송 플랜)**: 출국 전 온라인 진료(Google Meet, 日·英) · **진료 시작 시 여권 사진면 제시** · 출국 전 카드 결제(1회 10만엔 한도, 분할 가능, Visa/Mastercard) · 사가와 익스프레스 냉장 배송 · **호텔에 냉장 의약품 배송 사전 연락 필수**, Airbnb·프런트 상시 아님 조건부 · **수취인 이름 = 호텔 예약자 이름** · 결제 후 통상 1~2영업일 발송·약 1~2일, 수령 약 1주 전 완료 권장(당일 배송은 간사이 일부 별도) · 배송비 6박스 이하 ¥2,200·7박스 이상 ¥3,300 · 12펜 실효 합계 7.5mg **¥90,200**·10mg ¥120,200·12.5mg ¥159,200·15mg ¥198,200.
- 공통: **1박스 = 2펜**, 최대 24박스(48펜), 정기구독은 일본 거주자 전용(여행객 해당 없음), 의사 판단·재고 조건, 현재 용량 연속 처방 가능.
- 공식 페이지 간 불일치 병기: 홋카이도·오키나와 호텔 배송(한·일 방문객 페이지: 가능 +¥1,500 ↔ 일반 LP 영문: excl. Okinawa & Hokkaido) → `conflicting`.
- 반영: `cross-check-records` MIL visitor 10필드·price 10필드, `price-verification` 4F4-0141~0143·0296·0297, `cost-gaps` MIL medicine·consultation·certificate, `trip-feasibility` 2 시나리오.

### 12.4 D. Slim Clinic 증명서 비용 정책 — conflicting 유지

- 공식 FAQ(`kr.slim-clinic.beauty/guide/`) **업데이트 2026-12-20** 확인: "3,300엔은 처방 증명서 발급 비용, 약값과는 별도, 처방을 받으시는 모든 분께 필수" · "예약할 때 고른 처방 증명서를 빼고 싶어요 — **빼실 수 없어요**" → 예약 시 제외 불가. 공식 웹에는 현장 선택 가능 문구 없음.
- 기존 직접 이용 경험(2026-12-16, 개인정보·영수증 원문 제외 경험 기록만 보존): 현장 종이 문진표 7번 "원칙적으로 모든 분께 발행(3,300엔). ※처방 증명서가 필요하지 않으신 경우에는 스태프에게 말씀해 주세요" + 약값과 별도 ¥3,300 결제·영문 PDF 발급.
- 두 근거를 통합하지 않고 **`conflicting` 유지**(기본 최저가 자동 포함 안 함).
- 가격 계산 시나리오 분리: **증명서 포함**(A ¥100,500·B ¥114,900·C ¥143,900) / **제외 가능 시나리오**(A ¥97,200·B ¥111,600·C ¥140,600 — 공식 웹상 제외 불가이므로 참고 병기만).

### 12.5 3절. 병원별 실제 이용 가능 여부 6개 상태 분리 (218곳)

- `supplement-2026-12-28/clinic-availability-status.json`: 218곳 × `visitorPolicy`·`appointmentStatus`·`stockStatus`·`prescriptionStatus`·`pickupStatus`·`actuallyBookable`.
- 분포: visitorPolicy eligible_verified 9·eligible_recorded 17·not_eligible 4·unconfirmed 143·not_checked 45 / appointmentStatus 대부분 booking_channel_known_slot_unverified·unverified(slim은 2월 예약 미오픈) / stockStatus 기록 있음 16·미확인 202 / prescriptionStatus doctor_decides(외국인 가능 확인 병원)·미확인 / pickupStatus clinic_pickup 18·hotel_delivery 11·둘 다 2·unverified 187 / **actuallyBookable 전 218곳 unverified**.
- 완전한 총비용(`complete`) 시나리오 **0건** → **최저가 순위 미작성**(`lowestCostRanking: null`).

### 12.6 보완 후 수치 (10:12 KST 보완 직후 — 변경 전 → 후; 이후 v1.1 변경은 13절)

| 항목 | 변경 전 | 변경 후 |
|---|---:|---:|
| 기능① evidenceStatus: single_source / unverified / not_checked / conflicting | 1144 / 3607 / 480 / 1 | **1161 / 3590 / 480 / 1** |
| 기능① evidenceType: official_page / pickle_record / derived_arithmetic / pickle_cost_backfill | 63 / 649 / 315 / 39 | **93 / 633 / 318 / 36** |
| 기능② 상태: unpriced / partial / complete | 453 / 201 / 0 | **451 / 203 / 0** |
| 기능② 우선순위: high / medium / low | 562 / 65 / 27 | **562 / 57 / 35** |
| 기능② verificationStatus: official / estimated / derived / pickle_cost_backfill / pickle_recorded / unverified | 1010 / 147 / 131 / 39 / 416 / 3876 | **1028 / 213 / 130 / 36 / 404 / 3808** |
| 기능③ 판정: pending / conditional / infeasible / feasible | 314 / 98 / 22 / 2 | **314 / 98 / 20 / 4** |
| 기능④ verificationStatus: official_published / official_listed / derived_from_official / pickle_recorded | 5 / 43 / 131 / 186 | **10 / 47 / 129 / 179** |
| 기능④ finalPrice null | 414/414 | **414/414** |
| complete 총비용 병원 | 0 | **0** |

### 12.7 새로 추가한 공식 출처 (14건, `sources.json` `recheck2026_12_28_1000`)

1. https://kyoto-sclinic.com/price-page/ — 銀座美容クリニック京都院 公式料金一覧 (HTTP 200, dateModified 2026-12-14)
2. https://www.shimuraskinclinic.jp/beauty/diet/GLP1KOREA.html — しむら皮膚科 韓国語公式（韓国 방문객 가격） (200)
3. https://www.shimuraskinclinic.jp/price/diet-ladysthinhair.html — しむら皮膚科 公式料金（일본 가격표） (200)
4. https://megacli.jp/2026/08/mounjaro-drug-price/ — メガクリ 公式 마운자로 가격 (200, 最終更新 2026-12-06)
5. https://milc.info/mnj/inbmnj/inbmnj-ko.html — MIL CLINIC OSAKA 공식 방문객 페이지(한국어) (200)
6. https://milc.info/mnj/inbmnj/inbmnj-ja.html — MIL CLINIC OSAKA 공식 방문객 페이지(일본어) (200)
7. https://mil-clinic.com/lp/mounjaro/ — MIL CLINIC OSAKA 공식 LP (200)
8. https://kr.slim-clinic.beauty/guide/ — 슬림클리닉 공식 FAQ (200, 업데이트 2026-12-20)
9. https://kr.slim-clinic.beauty/ — 슬림클리닉 공식 예약·가격 페이지 (200)
10~13. 트립닷컴 호텔 4곳(몬토레 긴자·컴포트 호텔 하카타·삿포로 뷰 호텔 오도리 파크·호텔 우르빅 가고시마) — URL HTTP 200 재확인(가격 재조회 안 함)
14. https://minamitama-clinic.com/contents/kyouto-mounjaro/ — 제3자 칼럼(기존 잘못된 398,320 출처 확인용, 공식 근거로 미사용) (200)

`officialSources` 247 → **261건**(14건 추가), `sources.json` 갱신.

## 13. 2026-12-28 v1.1 후속 보완 — 잔여 오류 수정·최종 보완 검증

- 실행: 지시 「PR #34 잔여 오류 수정·최종 보완 검증 지시 v1.1」 · 확인 시각 **2026-12-28 10:57~11:02 KST**
- 기준: 직전 Pickle 커밋 `dbf7cbf55bfdb0d8adf7c26ec811fad43c920211` → 최신 main `7219734e21d0f8b8f7ac88c0b70a671d478f5066`을 `git merge --no-ff origin/main`으로 충돌 없이 동기화(기존 PR #34 파일·커밋 보존).
- 신규 산출물: `supplement-2026-12-28-followup/issue-resolution.json`(이슈 29건: 수정 24·무변경 5, 필수 14필드 전부 포함) · `supplement-2026-12-28-followup/followup-summary.md`
- 원칙: 기존 30개 핵심 보완 대상(A~E) 재조사·재변경 0건 · `supplement-2026-12-28/change-records.json`(40건) 삭제 없음 · `data/`·루트 `manifest.json`·앱·UI·APK 변경 0줄.

### 13.1 ① 1박 일정 feasible 판정 오류 수정

| 시나리오 | 수정 전 | 수정 후 |
|---|---|---|
| `clinic\|mill_clinic_osaka__1_night` | verdict `feasible` · arithmeticFeasible `true` · blockers `[]` | verdict **`pending`** · arithmeticFeasible **`null`** · actuallyBookable `unverified` · blockers **`["귀국편 출발·도착 시각 미확인"]`** |
| `clinic\|slim_clinic__1_night` | 동일 | 동일 |

- 참조 코리도어 `corr-flight-icn-kix-20270302-0303-1night-jinair1450`의 귀국편(2027-03-03) `departureTime`·`arrivalTime`이 null. 진에어 KIX→ICN 3/3 정기편 후보(LJ314·LJ316·LJ330·LJ356·LJ368·LJ384)는 공개 시간표에서 보이나 검색 목록의 '최저 결합 귀국편' 편명이 특정되지 않아 정확한 귀국 시각은 미확인.
- 자동 일관성 검사: 436개 시나리오·31개 코리도어에서 **귀국 시각이 없는 `feasible` 시나리오 0건 PASS**. 잔여 `feasible` 2건은 3/3 당일치기(`mill_clinic_osaka`·`slim_clinic`, 07:30 출발·18:00 귀국 검색 관측 기록 보존, 실제 좌석·운항 요일 미확인 유지).
- 집계: pending 314→**316** · conditional 98 · infeasible 20 · feasible 4→**2** (1_night|pending 111→113 · 1_night|feasible 2→0). `judgmentRules.returnTimeRule20261228_followup` 추가.

### 13.2 ② Shimura(`niigata_shimura_skin`) 외국인 이용 상태 정렬

- 공식 근거: https://www.shimuraskinclinic.jp/beauty/diet/GLP1KOREA.html · https://www.shimuraskinclinic.jp/reservation/ · https://www.shimuraskinclinic.jp/price/diet-ladysthinhair.html
- `clinic-availability-status.json`과 `cross-check-records/part-01.json`을 6개 항목에서 일치(상세 표는 `followup-summary.md` §3·`issue-resolution.json` FUP-20261228-02-01~02-12):
  1. 한국 여행객 진료 신청 가능: `true` (`4F1-01715` unconfirmed→true, official_page)
  2. 외국인 방문객 진료·예약 조건: `nonResidentPrescription=eligible` (`4F1-01716` unconfirmed→eligible) · 예약 방법 공식 웹 예약 폼으로 갱신(`4F1-01721`)
  3. 처방 여부·용량·수량은 의사 판단: `prescriptionStatus=doctor_decides` (`unverified`→`doctor_decides`, 보장 표현 없음)
  4. 12펜 처방 보장 여부: `twelvePensAvailable=unconfirmed` (`4F1-01719` null/not_checked→unconfirmed) — 12펜 가격표는 게시되나 체류 기간 필요량만 처방될 수 있음
  5. 12.5mg 이상 가격·처방 조건: 미공개(공식 가격표 10mg까지) — `4F1-01711~01714` unverified 유지 + sourceUrl·checkedAt 갱신
  6. 재고·수령: 재고 `unverified`, 클리닉 당일 수령 `true`(`pickupStatus=clinic_pickup`), 호텔 배송 `unverified`, 배송비 `送料無料`(일반 일본 가격표 공식 표기)
- 요약 집계: single_source 1161→**1166** · unverified 3590→**3586** · not_checked 480→**479** · conflicting 1 / official_page 93→**100** · pickle_record 633→**631** · none 4029→**4024** / prescriptionStatus doctor_decides 25→**26** · pickupStatus clinic_pickup 18→**19**.
- 기존 12펜 약가 수정(Shimura A ¥137,280 · B ¥179,520) 재등록·재계산 없음.

### 13.3 ③ MIL 직접 수령·호텔 배송 비용 분리

- `cost-gaps/part-01.json`의 MIL A/B/C `delivery`(amount 0 · not_applicable)는 `pickupPathId: "clinic_pickup"` · `pathScopeOnly: true` 전용으로 명시. `excludedAlternativePath`에 호텔 배송 경로 비용(6박스 이하 ¥2,200·7박스 이상 ¥3,300·홋카이도/오키나와 +¥1,500 conflicting)을 `includedInThisRecord: false`로 병기.
- MIL A/B/C `localTransfer`(null·unverified)도 `pickupPathId: "clinic_pickup"` 전용 — 경로 2(호텔 배송)는 병원 방문 없음으로 병원 왕복 이동비 미적용.
- `mil-clinic-paths.json`에 `pickupPathId`(path1=`clinic_pickup`, path2=`hotel_delivery`)·`costGapRefs20261228`·`costSeparation20261228Followup` 추가(경로 2 조건: 출국 전 온라인 진료·여권 사진면 제시·사전 카드 결제·호텔 사전 연락·수취인=호텔 예약자·사가와 냉장 배송, 12펜=6박스=2펜×6, 실효 합계 경로1 7.5mg ¥88,000~15mg ¥196,000 / 경로2 ¥90,200~¥198,200).
- 검증: `pathsCombinedInAnyTotal: 0` · `doubleCountedDeliveryFee: 0` · `doubleCountedHospitalTransfer: 0` — 두 경로 합산/중복 계산 0건 PASS. cost-gaps 금액·상태·건수 변화 없음.
- `recommended-schemas.json`: `feature2CostGapItem.properties.pickupPathId`(optional) · `feature2OptionalPickupPathFields` · `proposedCollections[supplementFollowup]` 추가.

### 13.4 ④ 미해결 5항목 최종 상태 점검 (새 공식 근거 없음 → 수정 0건)

| 항목 | 최종 상태 | 재확인 결과 |
|---|---|---|
| `kyoto_ginza_biyo` 외국인 조건·¥50,000 이상 상담료 문구 | `visitorPolicy unconfirmed` · 문구 불명확 유지 | 공식 가격표에 외국인 문구 없음 · `※¥50,000-以上会計の場合 カウンセリング料 無料 診察料` 행 그대로 |
| `mill_clinic_osaka` 예약 슬롯·용량별 재고·의사 처방 결정 | 슬롯·재고 `unverified` 유지 · 처방 `doctor_decides` | 공식 페이지에 실시간 슬롯·재고 없음 · 의사 판단 문구 확인 |
| `ecru_clinic_kyoto` 채혈 ¥3,300 vs ¥5,500 | **`conflicting` 유지** | 영문 공식 ¥3,300 ↔ 일본어 공식 ¥5,500 |
| `baba_totalcare` 10mg+ 재고·LINE 상담 정책 | **`conflicting` 유지** | 일본어 공식 '재고 없음→LINE 상담' ↔ 한국어 공식 '예약 페이지 예약·재고에 따라 준비 시간' |
| `panstar_miracle` 도크 종료 3/2 vs 3/3 | **`conflicting` 유지** · 코리도어 `infeasible` 유지 | 영문 공지(12/08): 2/11~3/2, 3/3 재개 ↔ 일본어 공식(12/24): 2/11~3/3 |

### 13.5 v1.1 후속 수치 (11:02 KST 기준)

| 항목 | v1.1 전 | v1.1 후 |
|---|---:|---:|
| 기능① evidenceStatus: single_source / unverified / not_checked / conflicting | 1161 / 3590 / 480 / 1 | **1166 / 3586 / 479 / 1** |
| 기능① evidenceType: official_page / pickle_record / none | 93 / 633 / 4029 | **100 / 631 / 4024** |
| 기능③ 판정: pending / conditional / infeasible / feasible | 314 / 98 / 20 / 4 | **316 / 98 / 20 / 2** |
| 귀국 시각 없는 feasible 시나리오 | 2 | **0** |
| availability prescriptionStatus: doctor_decides / unverified | 25 / 193 | **26 / 192** |
| availability pickupStatus: clinic_pickup / unverified | 18 / 187 | **19 / 186** |
| `complete` 병원 / `lowestCostRanking` / `finalPrice` null | 0 / null / 414 | **0 / null / 414 (유지)** |

### 13.6 v1.1 후속 확인 출처 (16건, `sources.json` `recheck2026_12_28_1100`)

- Shimura 공식 3페이지(GLP1KOREA.html · reservation/ · price/diet-ladysthinhair.html)
- 미해결 점검: kyoto-sclinic.com/price-page/ · ecru-clinic.com/mounjaro-en/ · ecru-clinic.com/menu/mounjaro/ · baba-totalcareclinic.com/private-practice/ · fukuoka-medicaldiet.jp/ko/ · panstarcruise.com/support/notice/321 · panstar.jp · milc.info/mnj/inbmnj/inbmnj-ko.html
- Jin Air 귀국편 확인 시도: jinair.com · 트립닷컴 1박 검색 목록 URL · tto-korea.net/jinair/ · flight.info/LJ314 · flight.mustarddata.com/airlines/jin-air/routes/KIX-ICN/ (공개 시간표 참고, 정확한 귀국편 특정 아님)

### 13.7 최종 검증

| 검증 | 결과 |
|---|---|
| 전체 JSON 파싱·중복 ID 0·필수 필드 누락 0 | PASS (25개 파일, `issue-resolution.json` 29건 × 14필드) |
| 기존 스키마 호환·각 JSON < 1MiB | PASS |
| 귀국 시각 없는 `feasible` 0건 · 경로별 배송비 합산/중복 0건 | PASS |
| `complete` 0곳 · `lowestCostRanking` null · `finalPrice` 전건 null | PASS |
| 개인정보·중국·Gemini·실제 지출·영수증·예약번호 | 0건 |
| `manifest.json` 파일 목록(23→25)·크기·SHA-256 재생성 · GitHub raw URL 재검증 | PASS |
| main 직접 수정·병합 | 없음(브랜치에 `origin/main` 병합만 수행) |
