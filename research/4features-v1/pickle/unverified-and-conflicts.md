# 4대 기능 v1.0 — 미확인 항목 및 충돌 목록 (Pickle 독립 조사)

- namespace: `research/4features-v1/pickle/` · sourceAgent: `pickle`
- 생성 시각(generatedAt): 2026-12-28T08:30:32+09:00
- 범위: 2027-02-15 ~ 2027-03-03 · 일본 단독 · 1인 · 병원 218곳(중요 비교 116 + 전 용량 가격 미확인 102)
- 원칙: 확인되지 않은 사항은 `unverified`/`conflicting`으로 남기고, 추정 금액을 확정 최저가에 포함하지 않는다. Muse·GPT 데이터 복사 없음, Gemini 제외.

## 1. 핵심 수치

| 구분 | 값 |
|---|---|
| 기능① 대조 레코드 | 5232건 (218곳 × 24필드) — unverified 3586, single_source 1166, not_checked 479, conflicting 1 ※v1.1 후속 반영 |
| 기능② 비용 항목 | 7194건 (218곳 × 3시나리오 × 11항목), 시나리오 요약 654건 — unpriced 451, partial 203 |
| 기능③ 실행 가능성 | 코리도어 31 · 병원 시나리오 436건 — pending 316, conditional 98, infeasible 20, feasible 2 (day_trip 2건만; v1.1에서 1박 feasible 2건 pending 정정) |
| 기능④ 가격 검증 | 414건 (실제 결제가 finalPrice 확인 0건 — 전건 null 유지) — listing_observed 32, historical 9, promo_advertised 7, official_published 10, derived_from_official 129, pickle_recorded 179, official_listed 47, official_listed_conflicting 1 |

## 2. 충돌(conflicting) 목록

### 2-1. 공식 출처·기존 기록 간 충돌

| # | 대상 | 내용 | 상태 | 근거 |
|---|---|---|---|---|
| 1 | `baba_totalcare` (bookingPolicy.10mgPlus) | 일본어 自由診療 페이지: "10mg 이상은 재고 없음 → LINE 사전 상담" → 한국어 해외거주자 페이지: "10mg 이상도 예약 페이지에서 예약, 재고에 따라 준비 시간" | conflicting | https://fukuoka-medicaldiet.jp/ko/ |
| 2 | `slim_clinic` (certificatePolicy) — 2026-12-28 재확인 | 공식 FAQ(업데이트 2026-12-20) "필수·예약 시 뺄 수 없음" vs 현장 문진표(12-16) "원칙 발행, 불필요 시 스태프에게 말씀" → conflicting 유지 / 기존: 처방증명서 ¥3,300 "모든 분 필수" ↔ 2026-12-16 현장 이용 경험: 별도 결제(선택 여지) | conflicting | https://kr.slim-clinic.beauty/ |
| 3 | `ferry-busan-osaka-panstar-miracle-drydock` (operatingStatus) | 2027-02-11~2027-03-03 운항 중단(재개 3/3) — 기존 기록(공지별 종료일 구분 없음) → 공식 영문 공지(panstarcruise.com/support/notice/321): Dock Period February 11 – March 2, 2027 / Resumption March 3 ↔ 공식 일본어 공지(panstar.jp, 2026-12-24): パンスターミラクル号 2027年2月11日~3月3日 — 종료일 표기 불일치(3/2 vs 3/3). 두 | conflicting | https://www.panstarcruise.com/support/notice/321 |
| 4 | `slim_clinic` (fee.certificate) | 공식 페이지 "처방 증명서 ¥3,300 모든 분 필수" ↔ 2026-12-16 현장 이용 경험 별도 결제(선택 여지) | conflicting (기본 최저가 자동 포함 안 함) | https://kr.slim-clinic.beauty/ · /guide/ |
| 5 | `ecru_clinic_kyoto` (fee.additional) | 채혈 검사 ¥3,300(영문·한국어 페이지) ↔ ¥5,500(일본어 페이지) | conflicting (페이지 간 불일치) | https://ecru-clinic.com/mounjaro-en/ ↔ /menu/mounjaro/ |
| 6 | `dmm_online` (delivery) | 기존 조사 기록 배송비 ¥550 ↔ 공식 페이지 진찰료·송료 0원(쿨便代 포함) | conflicting → 공식 0엔 반영, 구 기록 보존 | https://www.m-onlineclinic.com/ |
| 7 | `kanagawa_tifa_yokohama` (price.2.5mg.4pens) | 공식 메뉴 2본 7,900/15,800엔 ↔ 해설 페이지 2.5mg 4본 19,800엔 기재 | conflicting | https://yokohama.tifaclinic.jp/menu/ |
| 8 | `ckk_online` (contact.phone) | 정보 페이지에 전화번호 080-9410-5292 표기 ↔ 현 FAQ 전화 문의 불가 | conflicting | https://ckk-onlineclinic.tokyo/?page_id=26 |
| 9 | `kireipas_online` (deliveryFee) | 배송비 기존 기록 ↔ 공식 페이지 상충 미확정 | conflicting | 공식 페이지 |

### 2-2. 기존 데이터 내부 불일치 (기능② 비용 산정 관련 — 자동 계산) → **2026-12-28 보완 재검증으로 해결(아래 §9-1)**

| clinicId | 항목 | 기존 costBreakdown 값 | candidateTotals 값 | 비고 |
|---|---|---|---|---|
| `kyoto_ginza_biyo` | 시나리오 C 약값 | 398,320 | 209,400 | 두 백필 값 불일치 — 조사 우선 확인 대상 |
| `niigata_shimura_skin` | 시나리오 A 약값 | 171,600 | 137,280 | 두 백필 값 불일치 — 조사 우선 확인 대상 |
| `niigata_shimura_skin` | 시나리오 B 약값 | 224,400 | 179,520 | 두 백필 값 불일치 — 조사 우선 확인 대상 |
| `online_megacli` | 시나리오 A 약값 | 84,840 | 76,870 | 두 백필 값 불일치 — 조사 우선 확인 대상 |

### 2-3. 숙박비: costBreakdown.lodging ↔ costTotals.lodgingYen 불일치 (23곳) → **2026-12-28 보완 재검증으로 원인 확인·분리(아래 §9-2)**

| clinicId | costBreakdown.lodging | costTotals.lodgingYen |
|---|---|---|
| `aichi_east_ekimae_chain` | 19,917 | 20,337 |
| `baba_totalcare` | 14,895 | 15,315 |
| `kagoshima_mitsui_chuo` | 5,608 | 5,948 |
| `kagoshima_ramyu` | 5,608 | 5,948 |
| `lpc_tenjin` | 14,895 | 15,415 |
| `muse_clara_sapporo` | 12,109 | 12,529 |
| `muse_kagoshima_mitsui` | 5,608 | 5,948 |
| `muse_nanairo_fukuoka` | 14,895 | 15,415 |
| `muse_tokyo_players` | 19,917 | 20,337 |
| `muse_tokyofit` | 19,917 | 20,337 |
| `sapporo_clara_beauty` | 12,109 | 12,529 |
| `sapporo_yushin_naika` | 12,109 | 12,529 |
| `soma_clinic` | 19,917 | 20,337 |
| `almond_tokyo` | 19,917 | 20,337 |
| `fast_clinic_omori` | 19,917 | 20,537 |
| `kagoshima_atoll` | 5,608 | 5,948 |
| `kagoshima_femtech` | 5,608 | 5,948 |
| `kagoshima_fukumoto` | 5,608 | 5,948 |
| `modena_tenjin` | 14,895 | 15,415 |
| `oshima_shibuya` | 19,917 | 20,337 |
| `sapporo_nishi_naika` | 12,109 | 12,689 |
| `sapporo_ssc_beauty` | 12,109 | 12,529 |
| `tokyo_silk` | 19,917 | 20,337 |

(상한 60곳 표시 — 전체 23건은 데이터에서 재확인 가능)

## 3. 전역 미확인 항목 (기능 공통)

| 항목 | 상태 | 설명 |
|---|---|---|
| 항공·선박 실제 결제가(finalPrice) | 미확인(전건 null) | 로그인·예약·결제 시도 없음 — 검색 목록가/공식 운임표만 확인 |
| 숙박 실제 결제가 | 미확인(전건 null) | 트립닷컴 검색 목록가만, 세금 포함 표시이나 예약·결제 미확인 |
| 객실 냉장고의 의약품 보관 적합성 | 미확인 | 객실 냉장고 유무만 확인, 온도·보관 조건 미확인(존재≠적합) |
| 공항→도심 소요시간(가정 사용 게이트웨이) | 가정(assumption) | FUK 15 · NRT 70 · YGJ 20 · KMQ 40 · KIJ 25 · NGS 40 · AOJ 20 · FSZ 30 · KMI 20 · TKS 25 · HNA 35 · FUK-PORT 10 · OSAKA-PORT 20 · TSUSHIMA 10 · SAKAIMINATO-PORT 20분 |
| 입국심사·수하물 45분, 귀국 전 여유 120분, 진료 60분, 도보·대기 10분 | 가정 | 공식 안내 미확인 — trip-feasibility의 assumptions에 명시 |
| 항공 운항 요일·날짜별 예약 가능 좌석 | 미확인 | 대부분 2027-03-03(수) 검색 목록가 기준, 2월 날짜별 실조회는 표본만 |
| 국제 왕복 운임(병원별 costBreakdown) | listing_observed | 판매처 검색 목록 관측가 — 실제 예약·최종 결제 미확인 |
| 병원 재고 | 대부분 미확인 | 218곳 중 실제 재고 문구 확인 16곳 — 나머지 공식 재고 정보 없음 |
| 외국인/비거주자 처방 가능 | 미확인 다수 | 확인 29 · 미확인 144 · 미조사 45 |
| 진료 시간 | 미확인 다수 | 확인 89곳, 미확인 128곳 |
| 부관훼리 2월 얼리버드·유류할증료 | 미확인 | 2026-12-28 접속 실패(HTTP 000) |
| 2027-01-01 이후 가격 변경(슬림 5mg 등) | 반영됨(조건부) | 5mg ¥20,000은 12/31 방문분까지, 1/1부터 ¥22,700 — 시나리오 대상 용량 아님 |
| 온라인 전용 병원 수령 도시 | 대부분 미확인 | 218곳 중 수령 도시 최적화 확인 2곳 |

## 4. 비용 항목별 미확인 현황 (기능②)

| costType | 라벨 | 미확인 건수(654 시나리오 중) |
|---|---|---|
| `clinicMandatoryFee` | 필수 진료·처방 수수료 | 654 |
| `localTransfer` | 병원·수령 장소 추가 이동비 | 639 |
| `certificate` | 증명서 비용 | 573 |
| `medicine` | 약값 | 453 |
| `lodging` | 숙박비 | 390 |
| `japanLocalTransport` | 일본 현지 교통비 | 318 |
| `internationalTransport` | 국제 항공·선박 왕복비 | 255 |
| `consultation` | 초진료·재진료 | 246 |
| `koreaLocalTransport` | 서울↔출발 공항·항만 교통비 | 135 |
| `taxAndPaymentFee` | 세금·필수 결제 수수료 | 123 |
| `delivery` | 배송·냉장배송비 | 90 |

## 5. 기능① 필드별 evidenceStatus 분포

| fieldName | single_source | unverified | not_checked | conflicting |
|---|---:|---:|---:|---:|
| `price.7.5mg.1pen` | 78 | 140 | 0 | 0 |
| `price.7.5mg.4pens` | 80 | 138 | 0 | 0 |
| `price.7.5mg.12pens` | 80 | 138 | 0 | 0 |
| `price.10mg.1pen` | 56 | 162 | 0 | 0 |
| `price.10mg.4pens` | 58 | 160 | 0 | 0 |
| `price.10mg.12pens` | 58 | 160 | 0 | 0 |
| `price.12.5mg.1pen` | 24 | 194 | 0 | 0 |
| `price.12.5mg.4pens` | 24 | 194 | 0 | 0 |
| `price.12.5mg.12pens` | 24 | 194 | 0 | 0 |
| `price.C.mixed12pens` | 24 | 194 | 0 | 0 |
| `visitor.foreignPatientAccepted` | 29 | 144 | 45 | 0 |
| `visitor.nonResidentPrescription` | 29 | 143 | 46 | 0 |
| `visitor.koreanSupport` | 27 | 144 | 47 | 0 |
| `visitor.maxPrescriptionMonths` | 40 | 0 | 178 | 0 |
| `visitor.twelvePensAvailable` | 61 | 0 | 157 | 0 |
| `stock.status` | 16 | 202 | 0 | 0 |
| `booking.method` | 65 | 151 | 2 | 0 |
| `booking.hours` | 89 | 128 | 1 | 0 |
| `pickup.sameDayPickup` | 40 | 177 | 1 | 0 |
| `pickup.hotelDelivery` | 28 | 188 | 2 | 0 |
| `pickup.shipping` | 50 | 167 | 1 | 0 |
| `fee.consultation` | 136 | 82 | 0 | 0 |
| `fee.certificate` | 25 | 192 | 0 | 1 |
| `fee.additional` | 3 | 215 | 0 | 0 |

## 6. 병원별 미확인 항목 (218곳)

각 병원의 기능① 미확인/미조사 필드와 기능② 시나리오 상태·미확인 비용 항목. 우선순위는 기능② `priorityRule`(약값/국제운임/진찰료 미확인=high).

| clinicId | 병원명 | 기능① 미확인 필드 수 (미확인/미조사) | 기능② A/B/C 상태 | A 미확인 비용 항목 | 우선순위 |
|---|---|---|---|---|---|
| `aichi_ace_clinic` | エースクリニック 名古屋院 | 20 (18/2) | unpriced / partial / unpriced | medicine, clinicMandatoryFee, certificate, localTransfer | high |
| `aichi_east_ekimae_chain` | イースト駅前クリニック (전국 체인·온라인) | 12 (12/0) | partial / partial / unpriced | clinicMandatoryFee, certificate, localTransfer | medium |
| `aichi_terrace_nayabashi` | テラッセ納屋橋ファミリークリニック | 11 (9/2) | partial / partial / partial | clinicMandatoryFee, certificate | low |
| `akita_tokyo_biyo` | 東京美容外科 秋田院 | 19 (17/2) | partial / unpriced / unpriced | consultation, clinicMandatoryFee, certificate, localTransfer, internationalTransport, japanLocalTransport, lodging | high |
| `aomori_tokyo_biyo` | 東京美容外科 青森院 | 19 (17/2) | partial / unpriced / unpriced | consultation, clinicMandatoryFee, certificate, localTransfer, internationalTransport, japanLocalTransport, lodging | high |
| `auravita` | Auravita (제휴 あしたのクリニック) | 18 (15/3) | partial / partial / partial | clinicMandatoryFee, certificate, delivery, localTransfer, internationalTransport, koreaLocalTransport, japanLocalTransport, lodging | high |
| `baba_totalcare` | 바바 토털케어 클리닉 | 4 (3/1) | partial / partial / partial | clinicMandatoryFee, localTransfer | low |
| `bao_clinic` | BAO CLINIC | 10 (9/1) | partial / unpriced / unpriced | clinicMandatoryFee, delivery, localTransfer, internationalTransport, koreaLocalTransport, japanLocalTransport, lodging | high |
| `ckk_online` | CKK 온라인 클리닉 | 5 (3/2) | partial / partial / partial | clinicMandatoryFee, localTransfer, internationalTransport, koreaLocalTransport, japanLocalTransport, lodging | high |
| `dmm_online` | DMM 온라인 클리닉 | 14 (13/1) | partial / partial / unpriced | clinicMandatoryFee, localTransfer, internationalTransport, koreaLocalTransport, japanLocalTransport, lodging | high |
| `ehime_ikegawa_clinic` | 池川内科・神経内科 | 10 (8/2) | partial / partial / partial | clinicMandatoryFee, certificate, localTransfer | medium |
| `ehime_k_clinic_matsuyama` | K clinic (Kクリニック) | 18 (16/2) | partial / partial / unpriced | consultation, clinicMandatoryFee, certificate, localTransfer | high |
| `geunal_clinic` | 그날 클리닉 (그나르 미용클리닉) | 6 (6/0) | partial / partial / unpriced | clinicMandatoryFee, localTransfer | low |
| `hiroshima_junkanki` | 広島循環器クリニック | 14 (12/2) | partial / partial / unpriced | consultation, clinicMandatoryFee, certificate, localTransfer | high |
| `hiroshima_wellness` | 広島ウェルネスクリニック | 15 (13/2) | partial / partial / unpriced | clinicMandatoryFee, certificate | low |
| `hiroshima_yamamoto_naika` | やまもと内科クリニック | 13 (11/2) | partial / partial / partial | consultation, clinicMandatoryFee, certificate, localTransfer, taxAndPaymentFee | high |
| `hyogo_oomikai_kobe` | 大美会クリニック 神戸院 | 15 (15/0) | partial / partial / unpriced | clinicMandatoryFee, certificate, localTransfer, lodging | medium |
| `ishikawa_akiba_hifuka` | あきば皮膚科クリニック | 17 (15/2) | partial / unpriced / unpriced | clinicMandatoryFee, certificate, localTransfer, internationalTransport, japanLocalTransport, lodging | high |
| `iwate_kitakami_ekimae` | きたかみ駅前内科クリニック | 9 (9/0) | partial / partial / partial | clinicMandatoryFee, certificate, japanLocalTransport, lodging | medium |
| `japan_web_clinic` | JAPAN WEB CLINIC (리츠 미용외과 中津) | 14 (13/1) | partial / partial / unpriced | clinicMandatoryFee, delivery, localTransfer, internationalTransport, koreaLocalTransport, japanLocalTransport, lodging | high |
| `jwc_webcuri` | JWC / 웨브크리 (리츠 미용외과 오사카원) | 13 (12/1) | partial / partial / unpriced | clinicMandatoryFee, delivery, localTransfer, internationalTransport, koreaLocalTransport, japanLocalTransport, lodging | high |
| `kagawa_kaji_iin` | 加地医院 | 18 (16/2) | partial / unpriced / unpriced | clinicMandatoryFee, certificate, localTransfer | medium |
| `kagawa_takaoka_hifuka` | 武岡皮膚科クリニック 高松院 | 16 (14/2) | partial / partial / unpriced | consultation, clinicMandatoryFee, certificate, localTransfer | high |
| `kagawa_tanimoto_naika` | たにもと内科・循環器クリニック | 21 (19/2) | partial / unpriced / unpriced | consultation, clinicMandatoryFee, certificate, localTransfer | high |
| `kagoshima_mitsui_chuo` | 鹿児島三井中央クリニック | 17 (17/0) | partial / unpriced / unpriced | clinicMandatoryFee | low |
| `kagoshima_ramyu` | 鹿児島ラミュー美容形成外科クリニック | 21 (19/2) | partial / unpriced / unpriced | consultation, clinicMandatoryFee, certificate, localTransfer | high |
| `kanagawa_aozora_shinyokohama` | あおぞら新横浜クリニック | 13 (11/2) | partial / partial / partial | clinicMandatoryFee, certificate, localTransfer, lodging, taxAndPaymentFee | medium |
| `kanagawa_haru_naika` | はる内科クリニック | 12 (10/2) | partial / partial / partial | clinicMandatoryFee, certificate, localTransfer, lodging | medium |
| `kanagawa_hongodai_home` | 本郷台ホームクリニック | 16 (14/2) | partial / partial / unpriced | clinicMandatoryFee, certificate, localTransfer, lodging | medium |
| `kanagawa_totsuka_medical` | 東戸塚メディカルクリニック | 13 (11/2) | partial / partial / partial | consultation, clinicMandatoryFee, certificate, localTransfer, lodging | high |
| `kanagawa_yokohama_front` | 横浜フロントクリニック | 19 (17/2) | partial / unpriced / unpriced | clinicMandatoryFee, certificate, localTransfer, lodging | medium |
| `kanagawa_yokohama_online` | 横浜オンラインクリニック | 14 (12/2) | partial / partial / unpriced | clinicMandatoryFee, certificate, localTransfer, lodging | medium |
| `kireipas_online` | 키레이패스 온라인 | 19 (16/3) | partial / partial / partial | clinicMandatoryFee, certificate, delivery, localTransfer, internationalTransport, koreaLocalTransport, japanLocalTransport, lodging | high |
| `kizaki_dental_kumamoto` | 치과처 간자키 (구마모토) | 13 (13/0) | partial / partial / unpriced | clinicMandatoryFee, delivery, localTransfer, internationalTransport, koreaLocalTransport, japanLocalTransport, lodging | high |
| `kochi_akebono` | あけぼのクリニック | 15 (13/2) | partial / partial / unpriced | clinicMandatoryFee, certificate, localTransfer, internationalTransport, japanLocalTransport, lodging | high |
| `koyomi_clinic` | こよみ 클리닉 (코요미) | 15 (15/0) | partial / partial / partial | clinicMandatoryFee, certificate, delivery, localTransfer, internationalTransport, koreaLocalTransport, japanLocalTransport, lodging | high |
| `kyoto_ginza_biyo` | 銀座美容クリニック 京都院 | 13 (11/2) | partial / partial / partial | clinicMandatoryFee, certificate, localTransfer, lodging | medium |
| `kyoto_oomikai` | 大美会クリニック 京都烏丸院 | 15 (15/0) | partial / partial / unpriced | clinicMandatoryFee, certificate, lodging | medium |
| `lpc_tenjin` | LPC 라피스 텐진 | 11 (8/3) | partial / partial / unpriced | clinicMandatoryFee, localTransfer | low |
| `mankuri` | マンクリ (Mankuri) | 18 (16/2) | partial / partial / partial | clinicMandatoryFee, certificate, delivery, localTransfer, internationalTransport, koreaLocalTransport, japanLocalTransport, lodging | high |
| `marugoto_beauty` | 마루고토 뷰티 (まるごとビューティー) | 14 (13/1) | partial / partial / partial | clinicMandatoryFee, certificate, localTransfer, internationalTransport, koreaLocalTransport, japanLocalTransport, lodging | high |
| `mill_clinic_osaka` | 밀 클리닉 오사카 (MIL CLINIC OSAKA) | 13 (12/1) | partial / partial / partial | clinicMandatoryFee, localTransfer | low |
| `minikuri` | 미니크리 (ミニクリ) | 18 (15/3) | partial / unpriced / unpriced | clinicMandatoryFee, certificate, localTransfer, internationalTransport, koreaLocalTransport, japanLocalTransport, lodging | high |
| `mirai_medical_hakata` | 미라이 메디컬 클리닉 (하카타) | 15 (15/0) | partial / unpriced / partial | clinicMandatoryFee, localTransfer | low |
| `muse_arcrish_hiroshima` | 아크리슈 히로시마 | 24 (19/5) | unpriced / unpriced / unpriced | medicine, consultation, clinicMandatoryFee, certificate, localTransfer, taxAndPaymentFee | high |
| `muse_buffalo_kyoto_kobe` | 버팔로 교토·고베 | 24 (19/5) | unpriced / unpriced / unpriced | medicine, consultation, clinicMandatoryFee, certificate, delivery, localTransfer, internationalTransport, koreaLocalTransport, japanLocalTransport, lodging, taxAndPaymentFee | high |
| `muse_clara_sapporo` | 클라라뷰티 삿포로 | 24 (19/5) | unpriced / unpriced / unpriced | medicine, consultation, clinicMandatoryFee, certificate, localTransfer, taxAndPaymentFee | high |
| `muse_eastcl_kanazawa` | 이스트역전 가나자와 | 24 (19/5) | unpriced / unpriced / unpriced | medicine, consultation, clinicMandatoryFee, certificate, localTransfer, internationalTransport, japanLocalTransport, lodging, taxAndPaymentFee | high |
| `muse_gbc_gifu` | GBC Gifu 온라인 | 24 (19/5) | unpriced / unpriced / unpriced | medicine, consultation, clinicMandatoryFee, certificate, delivery, localTransfer, internationalTransport, koreaLocalTransport, japanLocalTransport, lodging, taxAndPaymentFee | high |
| `muse_hiro_hakata` | Hiro Hakata | 24 (19/5) | unpriced / unpriced / unpriced | medicine, consultation, clinicMandatoryFee, certificate, localTransfer, taxAndPaymentFee | high |
| `muse_hiroshima_junkanki` | 히로시마순환기 | 22 (19/3) | unpriced / unpriced / unpriced | medicine, consultation, clinicMandatoryFee, certificate, localTransfer, taxAndPaymentFee | high |
| `muse_ikegawa_ehime` | 이케가와내과 에히메 (온라인) | 24 (19/5) | unpriced / unpriced / unpriced | medicine, consultation, clinicMandatoryFee, certificate, delivery, localTransfer, internationalTransport, koreaLocalTransport, japanLocalTransport, lodging, taxAndPaymentFee | high |
| `muse_kagoshima_mitsui` | 가고시마 미쓰이중앙 | 24 (19/5) | unpriced / unpriced / unpriced | medicine, consultation, clinicMandatoryFee, certificate, localTransfer, taxAndPaymentFee | high |
| `muse_kajiyama_kyoto` | 가지야마내과 교토 | 24 (19/5) | unpriced / unpriced / unpriced | medicine, consultation, clinicMandatoryFee, certificate, localTransfer, lodging, taxAndPaymentFee | high |
| `muse_mulbell` | 멀벨 온라인 도쿄 | 24 (19/5) | unpriced / unpriced / unpriced | medicine, consultation, clinicMandatoryFee, certificate, delivery, localTransfer, internationalTransport, koreaLocalTransport, japanLocalTransport, lodging, taxAndPaymentFee | high |
| `muse_nanairo_fukuoka` | 나나이로 후쿠오카 텐진 | 24 (19/5) | unpriced / unpriced / unpriced | medicine, consultation, clinicMandatoryFee, certificate, localTransfer, taxAndPaymentFee | high |
| `muse_odoripark_sapporo` | 오도리공원 멘즈클리닉 삿포로 | 24 (19/5) | unpriced / unpriced / unpriced | medicine, consultation, clinicMandatoryFee, certificate, localTransfer, taxAndPaymentFee | high |
| `muse_okinawa_skincare` | 오키나와스킨케어 나하 | 24 (19/5) | unpriced / unpriced / unpriced | medicine, consultation, clinicMandatoryFee, certificate, localTransfer, taxAndPaymentFee | high |
| `muse_takimot_kyoto` | 다키모토내과 교토 | 13 (8/5) | partial / partial / partial | clinicMandatoryFee, certificate, localTransfer, lodging | medium |
| `muse_terase_nagoya` | 테라세 나야바시 나고야 | 24 (19/5) | unpriced / unpriced / unpriced | medicine, consultation, clinicMandatoryFee, certificate, localTransfer, taxAndPaymentFee | high |
| `muse_tokyo_players` | 도쿄플레이어즈 에비스 | 24 (19/5) | unpriced / unpriced / unpriced | medicine, consultation, clinicMandatoryFee, certificate, localTransfer, taxAndPaymentFee | high |
| `muse_tokyofit` | 도쿄핏/스킨랩 고탄다 | 24 (19/5) | unpriced / unpriced / unpriced | medicine, consultation, clinicMandatoryFee, certificate, localTransfer, taxAndPaymentFee | high |
| `muse_totalskin_matsuyama` | 토탈스킨 마쓰야마 | 24 (19/5) | unpriced / unpriced / unpriced | medicine, consultation, clinicMandatoryFee, certificate, localTransfer, taxAndPaymentFee | high |
| `muse_velvaere_nagoya` | 베르베레 혼진 나고야 | 12 (7/5) | partial / partial / partial | clinicMandatoryFee, certificate, localTransfer | medium |
| `muse_yamamoto_yonago` | 야마모토클리닉 요나고 | 24 (19/5) | unpriced / unpriced / unpriced | medicine, consultation, clinicMandatoryFee, certificate, localTransfer, internationalTransport, japanLocalTransport, lodging, taxAndPaymentFee | high |
| `muse_yokohama_online` | Yokohama 온라인 | 24 (19/5) | unpriced / unpriced / unpriced | medicine, consultation, clinicMandatoryFee, certificate, delivery, localTransfer, internationalTransport, koreaLocalTransport, japanLocalTransport, lodging, taxAndPaymentFee | high |
| `nagasaki_honda_naika` | 長崎駅前ほんだ内科・内視鏡クリニック | 15 (13/2) | partial / partial / unpriced | clinicMandatoryFee, certificate, localTransfer, internationalTransport, japanLocalTransport, lodging | high |
| `nagasaki_sasa_central` | 佐々セントラルビューティー | 19 (17/2) | partial / unpriced / unpriced | consultation, clinicMandatoryFee, certificate, localTransfer, internationalTransport, japanLocalTransport, lodging, taxAndPaymentFee | high |
| `nagasaki_shirakawa_iki` | しらかわ内科クリニック | 16 (14/2) | partial / partial / unpriced | clinicMandatoryFee, certificate, localTransfer, internationalTransport, japanLocalTransport, lodging | high |
| `niigata_kobayashi_naika` | こばやし内科クリニック | 15 (13/2) | partial / partial / unpriced | clinicMandatoryFee, certificate, localTransfer, internationalTransport, japanLocalTransport, lodging | high |
| `niigata_shibata_hirata` | 新発田ひらた内科クリニック | 15 (13/2) | partial / partial / unpriced | clinicMandatoryFee, certificate, localTransfer, internationalTransport, japanLocalTransport, lodging | high |
| `niigata_shimura_skin` | しむら皮膚科クリニック | 14 (12/2) | partial / partial / unpriced | clinicMandatoryFee, certificate, localTransfer, internationalTransport, japanLocalTransport, lodging | high |
| `no_name_beauty` | No Name Beauty (のなめ) | 18 (15/3) | partial / partial / unpriced | clinicMandatoryFee, certificate, delivery, localTransfer, internationalTransport, koreaLocalTransport, japanLocalTransport, lodging | high |
| `oita_ginza_biyo_dai` | 銀座美容クリニック大分院 | 10 (8/2) | partial / partial / partial | clinicMandatoryFee, certificate, localTransfer, lodging | medium |
| `oita_naika_jin` | 大分内科腎クリニック | 18 (16/2) | partial / unpriced / unpriced | clinicMandatoryFee, certificate, localTransfer, lodging | medium |
| `okayama_oomikai` | 大美会クリニック 岡山院 | 15 (15/0) | partial / partial / unpriced | clinicMandatoryFee, certificate, localTransfer | medium |
| `okayama_yamashita` | 山下クリニック | 11 (9/2) | partial / partial / partial | clinicMandatoryFee, certificate, localTransfer | medium |
| `okinawa_mf_beauty` | MFビューティークリニック | 21 (19/2) | partial / unpriced / unpriced | consultation, clinicMandatoryFee, certificate, localTransfer, japanLocalTransport, lodging, taxAndPaymentFee | high |
| `online_clinic_fore` | クリニックフォア (CLINIC FOR) | 12 (12/0) | partial / partial / unpriced | clinicMandatoryFee, certificate, localTransfer, internationalTransport, koreaLocalTransport, japanLocalTransport, lodging | high |
| `online_kabukuri` | カブクリ (KABUKURI) | 7 (6/1) | partial / partial / partial | clinicMandatoryFee, certificate, localTransfer, internationalTransport, koreaLocalTransport, japanLocalTransport, lodging | high |
| `online_megacli` | メガクリ (MEGACLI) | 18 (16/2) | partial / unpriced / unpriced | clinicMandatoryFee, certificate, localTransfer, internationalTransport, koreaLocalTransport, japanLocalTransport, lodging | high |
| `online_ouchide` | おうちでクリニック | 15 (13/2) | partial / partial / unpriced | clinicMandatoryFee, certificate, localTransfer, internationalTransport, koreaLocalTransport, japanLocalTransport, lodging | high |
| `online_rebakuri` | レバクリ (LEVA) | 16 (14/2) | partial / partial / unpriced | clinicMandatoryFee, certificate, localTransfer, internationalTransport, koreaLocalTransport, japanLocalTransport, lodging | high |
| `online_sugukuru` | スグクルクリニック | 15 (15/0) | partial / unpriced / unpriced | clinicMandatoryFee, certificate, localTransfer, internationalTransport, koreaLocalTransport, japanLocalTransport, lodging | high |
| `pertica_ginza` | 페르티카 클리니카 긴자 | 9 (8/1) | partial / partial / unpriced | clinicMandatoryFee, localTransfer | low |
| `saitama_omiya_central` | 大宮中央クリニック | 18 (16/2) | partial / unpriced / unpriced | clinicMandatoryFee, certificate, localTransfer, japanLocalTransport, lodging | medium |
| `saitama_omiya_evergreen` | 大宮エヴァグリーンクリニック | 20 (18/2) | partial / unpriced / unpriced | clinicMandatoryFee, certificate, localTransfer, japanLocalTransport, lodging | medium |
| `saitama_takanashi_iin` | 高梨医院 | 14 (12/2) | partial / partial / partial | consultation, clinicMandatoryFee, certificate, localTransfer, japanLocalTransport, lodging | high |
| `saitama_yanasegawa_family` | 柳瀬川ファミリークリニック | 12 (10/2) | partial / partial / partial | clinicMandatoryFee, certificate, localTransfer, japanLocalTransport, lodging | medium |
| `sapporo_clara_beauty` | クララビューティクリニック 札幌院 (클라라 뷰티 삿포로) | 9 (9/0) | partial / partial / partial | clinicMandatoryFee, certificate, localTransfer | medium |
| `sapporo_kisui` | 綺翠 -kisui Clinic | 10 (10/0) | partial / partial / partial | consultation, clinicMandatoryFee, certificate, localTransfer | high |
| `sapporo_odori_park_mens` | 大通公園メンズクリニック (오도리공원 멘즈) | 10 (10/0) | partial / partial / unpriced | clinicMandatoryFee, localTransfer | low |
| `sapporo_yushin_naika` | ゆうしん内科 (유신내과) | 9 (9/0) | partial / partial / partial | clinicMandatoryFee, certificate, localTransfer | medium |
| `sendai_east_ekimae` | イースト駅前クリニック 仙台院 | 16 (14/2) | partial / partial / unpriced | clinicMandatoryFee, certificate, localTransfer | medium |
| `sendai_igarashi_naika` | 五十嵐内科 | 17 (15/2) | partial / partial / unpriced | clinicMandatoryFee, certificate, localTransfer | medium |
| `sendai_snow_clinic` | 仙台駅前 スノークリニック 美容皮膚科 (SNOW CLINIC) | 17 (15/2) | partial / partial / unpriced | clinicMandatoryFee, certificate, localTransfer | medium |
| `sendai_takahashi_naika` | たかはし内科 | 17 (15/2) | partial / partial / unpriced | clinicMandatoryFee, certificate, localTransfer, taxAndPaymentFee | medium |
| `shimane_hamamoto_matsue` | はまもとクリニック | 11 (9/2) | partial / partial / partial | clinicMandatoryFee, certificate, localTransfer, internationalTransport, japanLocalTransport, lodging | high |
| `shimane_okuda_matsue` | 心と体の診療所 おくだクリニック | 16 (14/2) | partial / partial / unpriced | clinicMandatoryFee, certificate, localTransfer, internationalTransport, japanLocalTransport, lodging | high |
| `shimane_tamayu_matsue` | たまゆ内科クリニック | 11 (9/2) | partial / partial / partial | clinicMandatoryFee, certificate, localTransfer, internationalTransport, japanLocalTransport, lodging | high |
| `shizuoka_bonheur` | エイジングケア ボヌール | 20 (18/2) | partial / unpriced / unpriced | clinicMandatoryFee, certificate, localTransfer, internationalTransport, japanLocalTransport, lodging | high |
| `ecru_clinic_kyoto` | エクリュクリニック (Ecru Clinic Kyoto) | 12 (7/5) | partial / partial / unpriced | clinicMandatoryFee, localTransfer, internationalTransport, koreaLocalTransport, japanLocalTransport, lodging, taxAndPaymentFee | high |
| `shizuoka_fuji_zaitaku` | 富士在宅診療所 | 19 (17/2) | partial / partial / unpriced | clinicMandatoryFee, certificate, localTransfer, internationalTransport, japanLocalTransport, lodging | high |
| `shizuoka_hanafusa` | はなふさ皮膚科 静岡院 | 20 (18/2) | partial / unpriced / unpriced | clinicMandatoryFee, certificate, localTransfer, internationalTransport, japanLocalTransport, lodging | high |
| `shizuoka_nagamatsu` | 永松医院 | 17 (15/2) | partial / partial / unpriced | clinicMandatoryFee, certificate, localTransfer, internationalTransport, japanLocalTransport, lodging | high |
| `skinlab_tokyo` | 스킨랩 클리닉 도쿄 | 20 (17/3) | partial / partial / unpriced | consultation, clinicMandatoryFee, delivery, localTransfer, internationalTransport, koreaLocalTransport, japanLocalTransport, lodging | high |
| `slim_clinic` | 슬림클리닉 (AND미용외과·넥타클리닉) | 3 (3/0) | partial / partial / partial | clinicMandatoryFee, localTransfer | low |
| `soma_clinic` | soma clinic (도쿄 아자부주반) | 18 (16/2) | partial / partial / unpriced | consultation, clinicMandatoryFee, localTransfer | high |
| `tokushima_tamaki_aozora` | たまき青空病院 | 15 (13/2) | partial / partial / unpriced | clinicMandatoryFee, certificate, localTransfer, internationalTransport, japanLocalTransport, lodging | high |
| `tottori_central_yonago` | セントラルクリニック | 20 (18/2) | partial / unpriced / unpriced | consultation, clinicMandatoryFee, certificate, localTransfer, internationalTransport, japanLocalTransport, lodging | high |
| `tottori_kurayoshi_endoscopy` | 倉吉シティ内視鏡クリニック | 19 (17/2) | partial / unpriced / unpriced | clinicMandatoryFee, certificate, localTransfer, internationalTransport, japanLocalTransport, lodging | high |
| `tottori_yorozu_clinic` | よろずクリニック 内科・消化器内科 | 21 (19/2) | partial / unpriced / unpriced | consultation, clinicMandatoryFee, certificate, localTransfer, internationalTransport, japanLocalTransport, lodging | high |
| `ub_clinic_online` | UB클리닉 온라인 | 15 (14/1) | partial / partial / partial | clinicMandatoryFee, delivery, localTransfer, internationalTransport, koreaLocalTransport, japanLocalTransport, lodging | high |
| `webcuri` | 웹크리 (ウェブクリ) | 22 (19/3) | partial / unpriced / unpriced | consultation, clinicMandatoryFee, certificate, delivery, localTransfer, internationalTransport, koreaLocalTransport, japanLocalTransport, lodging | high |
| `yamagata_kida_naika` | きだ内科クリニック | 11 (9/2) | partial / partial / partial | clinicMandatoryFee, certificate, localTransfer, japanLocalTransport, lodging | medium |
| `yamaguchi_tokyo_biyo_shimonoseki` | 東京美容外科 山口院 | 19 (17/2) | partial / unpriced / unpriced | consultation, clinicMandatoryFee, certificate, localTransfer, japanLocalTransport, lodging | high |
| `actually_online` | Actually, (액츄얼리) | 17 (13/4) | unpriced / unpriced / unpriced | medicine, clinicMandatoryFee, certificate, delivery, localTransfer, internationalTransport, koreaLocalTransport, japanLocalTransport, lodging | high |
| `aichi_gran_clinic` | グランクリニック | 22 (20/2) | unpriced / unpriced / unpriced | medicine, clinicMandatoryFee, certificate, localTransfer | high |
| `aichi_maru_clinic` | MARUクリニック | 23 (21/2) | unpriced / unpriced / unpriced | medicine, clinicMandatoryFee, certificate, localTransfer | high |
| `almond_tokyo` | 아몬드 클리닉 도쿄 | 9 (8/1) | partial / partial / unpriced | clinicMandatoryFee, localTransfer | low |
| `aomori_red_maple` | レッドメイプルクリニック | 23 (21/2) | unpriced / unpriced / unpriced | medicine, consultation, clinicMandatoryFee, certificate, localTransfer, internationalTransport, japanLocalTransport, lodging | high |
| `aomori_town_geka` | 青森タウン形成外科クリニック | 21 (19/2) | unpriced / unpriced / unpriced | medicine, clinicMandatoryFee, certificate, localTransfer, internationalTransport, japanLocalTransport, lodging | high |
| `aurelia_online` | AURELIA ONLINE (Chiaro) | 18 (15/3) | unpriced / unpriced / unpriced | medicine, clinicMandatoryFee, delivery, localTransfer, internationalTransport, koreaLocalTransport, japanLocalTransport, lodging | high |
| `chiba_ekimae_dm` | 千葉駅前糖尿病内科クリニック | 22 (20/2) | unpriced / unpriced / unpriced | medicine, clinicMandatoryFee, certificate, localTransfer, japanLocalTransport, lodging | high |
| `chiba_kubota_matsudo` | くぼたクリニック 松戸五香 | 22 (20/2) | unpriced / unpriced / unpriced | medicine, clinicMandatoryFee, certificate, localTransfer, japanLocalTransport, lodging | high |
| `chiba_naika_zaitaku` | 千葉内科在宅・美容皮膚科クリニック | 21 (19/2) | unpriced / unpriced / unpriced | medicine, clinicMandatoryFee, certificate, localTransfer, internationalTransport, koreaLocalTransport, japanLocalTransport, lodging | high |
| `chiba_nihei_family` | にへいファミリークリニック千葉 | 22 (20/2) | unpriced / unpriced / unpriced | medicine, clinicMandatoryFee, certificate, localTransfer, japanLocalTransport, lodging | high |
| `fast_clinic_omori` | The Fast Clinic (오모리) | 15 (14/1) | unpriced / unpriced / unpriced | medicine, clinicMandatoryFee, localTransfer | high |
| `fukushima_juno` | ジュノビューティークリニック 福島院 | 22 (20/2) | unpriced / unpriced / unpriced | medicine, consultation, clinicMandatoryFee, certificate, localTransfer, japanLocalTransport, lodging | high |
| `fukushima_town_iwaki` | タウン形成外科クリニック いわき院 | 21 (19/2) | unpriced / unpriced / unpriced | medicine, clinicMandatoryFee, certificate, localTransfer, japanLocalTransport, lodging | high |
| `fukushima_town_koriyama` | タウン形成外科クリニック 郡山院 | 21 (19/2) | unpriced / unpriced / unpriced | medicine, clinicMandatoryFee, certificate, localTransfer, japanLocalTransport, lodging | high |
| `goto_clinic` | 고토의원 | 14 (13/1) | unpriced / unpriced / unpriced | medicine, clinicMandatoryFee, localTransfer | high |
| `hiroshima_arcleesh` | アークリシュ美容皮フ科クリニック | 23 (21/2) | unpriced / unpriced / unpriced | medicine, clinicMandatoryFee, certificate, localTransfer | high |
| `hiroshima_kokomi` | ここみクリニック | 24 (22/2) | unpriced / unpriced / unpriced | medicine, consultation, clinicMandatoryFee, certificate, localTransfer | high |
| `hiroshima_kypros` | KYPROS痩身美容クリニック | 23 (21/2) | unpriced / unpriced / unpriced | medicine, clinicMandatoryFee, certificate, localTransfer | high |
| `hiroshima_nebula` | ネビュラクリニック 広島院 | 24 (22/2) | unpriced / unpriced / unpriced | medicine, consultation, clinicMandatoryFee, certificate, localTransfer | high |
| `hyogo_kobe_kitano` | 神戸北野クリニック | 23 (21/2) | unpriced / unpriced / unpriced | medicine, consultation, clinicMandatoryFee, certificate, localTransfer, lodging | high |
| `hyogo_kobe_motoyama` | 神戸元町呼吸器内科・アレルギークリニック | 24 (22/2) | unpriced / unpriced / unpriced | medicine, consultation, clinicMandatoryFee, certificate, localTransfer, lodging | high |
| `hyogo_kobe_okamoto_kids` | 神戸岡本キッズファミリークリニック | 23 (21/2) | unpriced / unpriced / unpriced | medicine, clinicMandatoryFee, certificate, localTransfer, lodging | high |
| `hyogo_loop_clinic` | LOOP CLINIC | 24 (22/2) | unpriced / unpriced / unpriced | medicine, consultation, clinicMandatoryFee, certificate, localTransfer, lodging | high |
| `ishikawa_kanazawa_futae` | 金沢ふたえのクリニック | 22 (20/2) | unpriced / unpriced / unpriced | medicine, consultation, clinicMandatoryFee, certificate, localTransfer, internationalTransport, japanLocalTransport, lodging, taxAndPaymentFee | high |
| `ishikawa_kanazawa_heart` | 金沢ハートクリニック きたがわ内科 | 24 (22/2) | unpriced / unpriced / unpriced | medicine, consultation, clinicMandatoryFee, certificate, localTransfer, internationalTransport, japanLocalTransport, lodging | high |
| `iwate_ibc_morioka` | 盛岡美容外科 アイビークリニック | 23 (21/2) | unpriced / unpriced / unpriced | medicine, consultation, clinicMandatoryFee, certificate, localTransfer, japanLocalTransport, lodging | high |
| `iwate_nanairo` | なないろのとびら診療所 | 22 (20/2) | unpriced / unpriced / unpriced | medicine, clinicMandatoryFee, certificate, localTransfer, japanLocalTransport, lodging | high |
| `iwate_oohinata` | 大日向医院 | 23 (21/2) | unpriced / unpriced / unpriced | medicine, consultation, clinicMandatoryFee, certificate, localTransfer, japanLocalTransport, lodging, taxAndPaymentFee | high |
| `iwate_town_morioka` | 盛岡タウン形成外科クリニック | 22 (20/2) | unpriced / unpriced / unpriced | medicine, clinicMandatoryFee, certificate, localTransfer, japanLocalTransport, lodging | high |
| `kagawa_sky_medical` | スカイメディカルクリニック | 21 (19/2) | unpriced / unpriced / unpriced | medicine, clinicMandatoryFee, certificate, localTransfer | high |
| `kagoshima_atoll` | アトールクリニック 鹿児島院 | 24 (22/2) | unpriced / unpriced / unpriced | medicine, consultation, clinicMandatoryFee, certificate, localTransfer | high |
| `kagoshima_femtech` | フェムテックKAGOSHIMAクリニック | 23 (21/2) | unpriced / unpriced / unpriced | medicine, clinicMandatoryFee, certificate, localTransfer | high |
| `kagoshima_fukumoto` | 福元クリニック | 23 (21/2) | unpriced / unpriced / unpriced | medicine, clinicMandatoryFee, certificate, localTransfer | high |
| `kanagawa_tifa_yokohama` | 美容皮膚科ティファクリニック横浜院 | 21 (19/2) | unpriced / unpriced / unpriced | medicine, clinicMandatoryFee, certificate, localTransfer, lodging | high |
| `kanagawa_unmed_motomachi` | UnMed Clinic Motomachi | 23 (21/2) | unpriced / unpriced / unpriced | medicine, clinicMandatoryFee, certificate, localTransfer, lodging | high |
| `kanagawa_yokohama_front_neuro` | 横浜フロント脳神経外科・泌尿器科 | 19 (19/0) | unpriced / unpriced / unpriced | medicine, clinicMandatoryFee, certificate, localTransfer, lodging, taxAndPaymentFee | high |
| `korea_minyoung_ginza` | 한국민영클리닉 긴자 | 13 (13/0) | unpriced / unpriced / unpriced | medicine, clinicMandatoryFee, localTransfer | high |
| `kumamoto_musashi_naika` | むさし内科クリニック | 23 (21/2) | unpriced / unpriced / unpriced | medicine, clinicMandatoryFee, certificate, localTransfer | high |
| `kumamoto_nakajima_naika` | 中嶋内科 | 24 (22/2) | unpriced / unpriced / unpriced | medicine, consultation, clinicMandatoryFee, certificate, localTransfer | high |
| `kumamoto_shimizu_shinchi` | 清水新地中山クリニック | 23 (21/2) | unpriced / unpriced / unpriced | medicine, clinicMandatoryFee, certificate, localTransfer | high |
| `kumamoto_tokunaga_naika` | とくなが内科胃腸科外科クリニック | 23 (21/2) | unpriced / unpriced / unpriced | medicine, clinicMandatoryFee, certificate, localTransfer | high |
| `kyoto_karasuma_skin` | 京都烏丸駅前皮フ科スキンクリニック・クリニーク京都烏丸 | 23 (21/2) | unpriced / unpriced / unpriced | medicine, clinicMandatoryFee, certificate, localTransfer, lodging | high |
| `kyoto_nebula` | ネビュラクリニック 京都院 | 23 (21/2) | unpriced / unpriced / unpriced | medicine, consultation, clinicMandatoryFee, certificate, localTransfer, lodging | high |
| `levios_shinsaibashi` | 레비오스 멘즈 신사이바시 | 18 (15/3) | unpriced / unpriced / unpriced | medicine, clinicMandatoryFee, certificate, localTransfer | high |
| `mbd_clinic` | MBD클리닉 우메다 | 17 (15/2) | unpriced / unpriced / unpriced | medicine, clinicMandatoryFee, certificate, localTransfer | high |
| `megami_clinic` | 메가미 클리닉 (메가쿠리) | 18 (17/1) | unpriced / unpriced / unpriced | medicine, consultation, clinicMandatoryFee, certificate, delivery, localTransfer, internationalTransport, koreaLocalTransport, japanLocalTransport, lodging | high |
| `minato_azabu` | みなと麻布クリニック | 20 (17/3) | unpriced / unpriced / unpriced | medicine, consultation, clinicMandatoryFee, certificate, delivery, localTransfer, internationalTransport, koreaLocalTransport, japanLocalTransport, lodging | high |
| `misel_umeda` | 미셀 클리닉 오사카 우메다 | 19 (15/4) | unpriced / unpriced / unpriced | medicine, clinicMandatoryFee, certificate, localTransfer | high |
| `miyazaki_akizuki_mj` | あきづきクリニックMJ | 23 (21/2) | unpriced / unpriced / unpriced | medicine, consultation, clinicMandatoryFee, certificate, localTransfer, internationalTransport, japanLocalTransport, lodging | high |
| `miyazaki_takahashi_nobeoka` | 髙橋医院美容皮膚科 | 22 (20/2) | unpriced / unpriced / unpriced | medicine, clinicMandatoryFee, certificate, localTransfer, internationalTransport, japanLocalTransport, lodging | high |
| `miyazaki_takiguchi` | 滝口内科 | 23 (21/2) | unpriced / unpriced / unpriced | medicine, clinicMandatoryFee, certificate, localTransfer, internationalTransport, japanLocalTransport, lodging, taxAndPaymentFee | high |
| `mm_clinic` | M&M CLINIC | 24 (19/5) | unpriced / unpriced / unpriced | medicine, consultation, clinicMandatoryFee, certificate, localTransfer, taxAndPaymentFee | high |
| `modena_tenjin` | 모데나 클리닉 텐진 본원 | 16 (15/1) | unpriced / unpriced / unpriced | medicine, clinicMandatoryFee, certificate, localTransfer | high |
| `muse_japannet_ginza` | JapanNet Ginza | 24 (19/5) | unpriced / unpriced / unpriced | medicine, consultation, clinicMandatoryFee, certificate, delivery, localTransfer, internationalTransport, koreaLocalTransport, japanLocalTransport, lodging, taxAndPaymentFee | high |
| `muse_lula` | 루라 (센다이·삿포로·고리야마·다카마쓰·히로시마·오카야마) | 24 (19/5) | unpriced / unpriced / unpriced | medicine, consultation, clinicMandatoryFee, certificate, delivery, localTransfer, internationalTransport, koreaLocalTransport, japanLocalTransport, lodging, taxAndPaymentFee | high |
| `muse_okibi` | 오키나와미용 나하 | 24 (19/5) | unpriced / unpriced / unpriced | medicine, consultation, clinicMandatoryFee, certificate, localTransfer, taxAndPaymentFee | high |
| `nagasaki_sasebo_skincare` | 佐世保皮ふ科スキンケアクリニック | 21 (19/2) | unpriced / unpriced / unpriced | medicine, clinicMandatoryFee, certificate, localTransfer, internationalTransport, japanLocalTransport, lodging | high |
| `nagoya_joy` | 나고야 조이 클리닉 (온라인) | 13 (13/0) | unpriced / unpriced / unpriced | medicine, clinicMandatoryFee, delivery, localTransfer, internationalTransport, koreaLocalTransport, japanLocalTransport, lodging | high |
| `niigata_lula_beauty` | ルラ美容クリニック 新潟院 | 23 (21/2) | unpriced / unpriced / unpriced | medicine, clinicMandatoryFee, certificate, localTransfer, internationalTransport, japanLocalTransport, lodging | high |
| `oita_hirakawa` | ひらかわ美容診療所 | 21 (19/2) | unpriced / unpriced / unpriced | medicine, clinicMandatoryFee, certificate, localTransfer, lodging | high |
| `oita_kankisen` | 大分循環器病院 | 21 (19/2) | unpriced / unpriced / unpriced | medicine, clinicMandatoryFee, certificate, localTransfer, lodging, taxAndPaymentFee | high |
| `okayama_east_ekimae` | イースト駅前クリニック 岡山院 | 22 (20/2) | unpriced / unpriced / unpriced | medicine, clinicMandatoryFee, certificate, localTransfer | high |
| `okayama_grace_skin` | グレーススキンクリニック | 22 (20/2) | unpriced / unpriced / unpriced | medicine, consultation, clinicMandatoryFee, certificate, localTransfer | high |
| `okayama_kurozumi_kurashiki` | くろずみ内科クリニック | 24 (22/2) | unpriced / unpriced / unpriced | medicine, consultation, clinicMandatoryFee, certificate, localTransfer | high |
| `okayama_mori_akaiwa` | 森クリニック | 24 (22/2) | unpriced / unpriced / unpriced | medicine, consultation, clinicMandatoryFee, certificate, localTransfer | high |
| `okayama_nishiguchi_urban` | 西口アーバンクリニック | 24 (22/2) | unpriced / unpriced / unpriced | medicine, consultation, clinicMandatoryFee, certificate, localTransfer | high |
| `okayama_ouji_kurashiki` | おうじクリニック | 23 (21/2) | unpriced / unpriced / unpriced | medicine, clinicMandatoryFee, certificate, delivery, localTransfer, internationalTransport, koreaLocalTransport, japanLocalTransport, lodging | high |
| `okayama_sugihara_kurashiki` | すぎはら眼科・循環器科内科 | 24 (22/2) | unpriced / unpriced / unpriced | medicine, consultation, clinicMandatoryFee, certificate, localTransfer | high |
| `okinawa_aragaki_geka` | 新垣形成外科 | 24 (22/2) | unpriced / unpriced / unpriced | medicine, consultation, clinicMandatoryFee, certificate, localTransfer, japanLocalTransport, lodging, taxAndPaymentFee | high |
| `okinawa_biyo_naha` | おきなわ美容クリニック | 23 (21/2) | unpriced / unpriced / unpriced | medicine, consultation, clinicMandatoryFee, certificate, localTransfer | high |
| `okinawa_blaze_clinic` | BLAZE CLINIC | 24 (22/2) | unpriced / unpriced / unpriced | medicine, consultation, clinicMandatoryFee, certificate, localTransfer | high |
| `okinawa_clara_naha` | クララ美容皮膚科 那覇院 | 22 (22/0) | unpriced / unpriced / unpriced | medicine, consultation, clinicMandatoryFee, certificate, localTransfer | high |
| `okinawa_hiro_clinic` | ひろ耳鼻科皮膚科形成外科 | 24 (22/2) | unpriced / unpriced / unpriced | medicine, consultation, clinicMandatoryFee, certificate, localTransfer, taxAndPaymentFee | high |
| `okinawa_skincare` | 沖縄スキンケアクリニック | 24 (22/2) | unpriced / unpriced / unpriced | medicine, consultation, clinicMandatoryFee, certificate, localTransfer, taxAndPaymentFee | high |
| `okinawa_yuiyui_naika` | ゆいゆい内科クリニック | 24 (22/2) | unpriced / unpriced / unpriced | medicine, consultation, clinicMandatoryFee, certificate, localTransfer, japanLocalTransport, lodging | high |
| `online_anata_okusuri` | あなたのおくすり相談窓口 | 19 (19/0) | unpriced / unpriced / unpriced | medicine, clinicMandatoryFee, certificate, localTransfer, internationalTransport, koreaLocalTransport, japanLocalTransport, lodging | high |
| `online_light_mental` | ライトメンタルクリニック | 19 (19/0) | unpriced / unpriced / unpriced | medicine, clinicMandatoryFee, certificate, localTransfer, internationalTransport, koreaLocalTransport, japanLocalTransport, lodging | high |
| `online_matsurika` | まつりかオンラインClinic | 19 (19/0) | unpriced / unpriced / unpriced | medicine, clinicMandatoryFee, certificate, localTransfer, internationalTransport, koreaLocalTransport, japanLocalTransport, lodging | high |
| `oshima_shibuya` | 시부야역앞 오시마 피부과 | 19 (15/4) | unpriced / unpriced / unpriced | medicine, clinicMandatoryFee, certificate, localTransfer | high |
| `oumi_imaizu` | 近江今津駅前メンタルクリニック | 21 (18/3) | unpriced / unpriced / unpriced | medicine, consultation, clinicMandatoryFee, certificate, localTransfer, internationalTransport, japanLocalTransport, lodging | high |
| `personal_care_lore` | パーソナルケア / LORE(ロア) | 21 (18/3) | unpriced / unpriced / unpriced | medicine, consultation, clinicMandatoryFee, certificate, delivery, localTransfer, internationalTransport, koreaLocalTransport, japanLocalTransport, lodging | high |
| `pokekuri` | 포케클리 (도쿄 에브리클리닉 운영) | 20 (18/2) | unpriced / unpriced / unpriced | medicine, consultation, clinicMandatoryFee, certificate, delivery, localTransfer, internationalTransport, koreaLocalTransport, japanLocalTransport, lodging | high |
| `private_skin_umeda` | 프라이빗 스킨 클리닉 (우메다/기타신치) | 19 (16/3) | unpriced / unpriced / unpriced | medicine, clinicMandatoryFee, certificate, localTransfer | high |
| `saitama_buraitz_urawa` | ブライツ美容クリニック 浦和院 | 22 (20/2) | unpriced / unpriced / unpriced | medicine, consultation, clinicMandatoryFee, certificate, localTransfer, japanLocalTransport, lodging | high |
| `sapporo_nishi_naika` | 西さっぽろ内科・糖尿病内科クリニック | 22 (20/2) | unpriced / unpriced / unpriced | medicine, clinicMandatoryFee, certificate, localTransfer | high |
| `sapporo_ssc_beauty` | SSCビューティークリニック | 22 (20/2) | unpriced / unpriced / unpriced | medicine, clinicMandatoryFee, certificate, localTransfer | high |
| `sendai_centrose` | セントローズクリニック | 23 (21/2) | unpriced / unpriced / unpriced | medicine, clinicMandatoryFee, certificate, localTransfer | high |
| `sendai_ta_clinic` | 仙台TAクリニック | 23 (21/2) | unpriced / unpriced / unpriced | medicine, clinicMandatoryFee, certificate, localTransfer, taxAndPaymentFee | high |
| `sendai_town_geka` | 仙台タウン形成外科クリニック | 21 (19/2) | unpriced / unpriced / unpriced | medicine, clinicMandatoryFee, certificate, localTransfer | high |
| `sendai_woodland` | ウッドランドクリニック | 24 (22/2) | unpriced / unpriced / unpriced | medicine, consultation, clinicMandatoryFee, certificate, localTransfer | high |
| `shimane_kazuki_matsue` | KAZUKIプライベートクリニック 松江院 | 21 (19/2) | unpriced / unpriced / unpriced | medicine, clinicMandatoryFee, certificate, localTransfer, internationalTransport, japanLocalTransport, lodging | high |
| `tbc_nagoya` | 도쿄 뷰티 온라인 클리닉 (TBC, 나고야) | 23 (19/4) | unpriced / unpriced / unpriced | medicine, consultation, clinicMandatoryFee, certificate, delivery, localTransfer, internationalTransport, koreaLocalTransport, japanLocalTransport, lodging | high |
| `tokushima_aizumi_tamaki` | 藍住たまき青空クリニック | 21 (19/2) | unpriced / unpriced / unpriced | medicine, clinicMandatoryFee, certificate, localTransfer, internationalTransport, japanLocalTransport, lodging | high |
| `tokushima_shelly` | シェリークリニック徳島院 | 22 (20/2) | unpriced / unpriced / unpriced | medicine, clinicMandatoryFee, certificate, localTransfer, internationalTransport, japanLocalTransport, lodging | high |
| `tokyo_every` | 도쿄 에브리 클리닉 | 23 (19/4) | unpriced / unpriced / unpriced | medicine, consultation, clinicMandatoryFee, certificate, delivery, localTransfer, internationalTransport, koreaLocalTransport, japanLocalTransport, lodging | high |
| `tokyo_silk` | 도쿄 실크 클리닉 | 16 (14/2) | unpriced / unpriced / unpriced | medicine, clinicMandatoryFee, localTransfer | high |
| `tottori_sakuragi_hiezu` | サクラギクリニック | 24 (22/2) | unpriced / unpriced / unpriced | medicine, consultation, clinicMandatoryFee, certificate, localTransfer, internationalTransport, japanLocalTransport, lodging, taxAndPaymentFee | high |
| `tottori_tominaga_otani_yonago` | 富長大谷内科クリニック | 23 (21/2) | unpriced / unpriced / unpriced | medicine, clinicMandatoryFee, certificate, localTransfer, internationalTransport, japanLocalTransport, lodging | high |
| `tottori_yamamoto_yonago` | 山本クリニック | 24 (22/2) | unpriced / unpriced / unpriced | medicine, consultation, clinicMandatoryFee, certificate, localTransfer, internationalTransport, japanLocalTransport, lodging | high |
| `yamaguchi_eminal` | エミナルクリニック 山口院 | 24 (22/2) | unpriced / unpriced / unpriced | medicine, consultation, clinicMandatoryFee, certificate, localTransfer, internationalTransport, japanLocalTransport, lodging | high |
| `beans_ikebukuro` | 池袋東口まめクリニック (Beans Clinic Ikebuku… | 15 (8/7) | partial / unpriced / unpriced | clinicMandatoryFee, delivery, localTransfer, internationalTransport, koreaLocalTransport, japanLocalTransport, lodging, taxAndPaymentFee | high |

## 7. 조사 우선순위 상위 (기능② high-priority 시나리오 상위 30곳)

| clinicId | 기준 시나리오 | 상태 | 미확인 수 | 미확인 항목 |
|---|---|---|---:|---|
| `muse_buffalo_kyoto_kobe` | A | unpriced | 11 | medicine, consultation, clinicMandatoryFee, certificate, delivery, localTransfer, internationalTransport, koreaLocalTransport, japanLocalTransport, lodging, taxAndPaymentFee |
| `muse_gbc_gifu` | A | unpriced | 11 | medicine, consultation, clinicMandatoryFee, certificate, delivery, localTransfer, internationalTransport, koreaLocalTransport, japanLocalTransport, lodging, taxAndPaymentFee |
| `muse_ikegawa_ehime` | A | unpriced | 11 | medicine, consultation, clinicMandatoryFee, certificate, delivery, localTransfer, internationalTransport, koreaLocalTransport, japanLocalTransport, lodging, taxAndPaymentFee |
| `muse_mulbell` | A | unpriced | 11 | medicine, consultation, clinicMandatoryFee, certificate, delivery, localTransfer, internationalTransport, koreaLocalTransport, japanLocalTransport, lodging, taxAndPaymentFee |
| `muse_yokohama_online` | A | unpriced | 11 | medicine, consultation, clinicMandatoryFee, certificate, delivery, localTransfer, internationalTransport, koreaLocalTransport, japanLocalTransport, lodging, taxAndPaymentFee |
| `muse_japannet_ginza` | A | unpriced | 11 | medicine, consultation, clinicMandatoryFee, certificate, delivery, localTransfer, internationalTransport, koreaLocalTransport, japanLocalTransport, lodging, taxAndPaymentFee |
| `muse_lula` | A | unpriced | 11 | medicine, consultation, clinicMandatoryFee, certificate, delivery, localTransfer, internationalTransport, koreaLocalTransport, japanLocalTransport, lodging, taxAndPaymentFee |
| `megami_clinic` | A | unpriced | 10 | medicine, consultation, clinicMandatoryFee, certificate, delivery, localTransfer, internationalTransport, koreaLocalTransport, japanLocalTransport, lodging |
| `minato_azabu` | A | unpriced | 10 | medicine, consultation, clinicMandatoryFee, certificate, delivery, localTransfer, internationalTransport, koreaLocalTransport, japanLocalTransport, lodging |
| `personal_care_lore` | A | unpriced | 10 | medicine, consultation, clinicMandatoryFee, certificate, delivery, localTransfer, internationalTransport, koreaLocalTransport, japanLocalTransport, lodging |
| `pokekuri` | A | unpriced | 10 | medicine, consultation, clinicMandatoryFee, certificate, delivery, localTransfer, internationalTransport, koreaLocalTransport, japanLocalTransport, lodging |
| `tbc_nagoya` | A | unpriced | 10 | medicine, consultation, clinicMandatoryFee, certificate, delivery, localTransfer, internationalTransport, koreaLocalTransport, japanLocalTransport, lodging |
| `tokyo_every` | A | unpriced | 10 | medicine, consultation, clinicMandatoryFee, certificate, delivery, localTransfer, internationalTransport, koreaLocalTransport, japanLocalTransport, lodging |
| `muse_eastcl_kanazawa` | A | unpriced | 9 | medicine, consultation, clinicMandatoryFee, certificate, localTransfer, internationalTransport, japanLocalTransport, lodging, taxAndPaymentFee |
| `muse_yamamoto_yonago` | A | unpriced | 9 | medicine, consultation, clinicMandatoryFee, certificate, localTransfer, internationalTransport, japanLocalTransport, lodging, taxAndPaymentFee |
| `webcuri` | A | partial | 9 | consultation, clinicMandatoryFee, certificate, delivery, localTransfer, internationalTransport, koreaLocalTransport, japanLocalTransport, lodging |
| `actually_online` | A | unpriced | 9 | medicine, clinicMandatoryFee, certificate, delivery, localTransfer, internationalTransport, koreaLocalTransport, japanLocalTransport, lodging |
| `ishikawa_kanazawa_futae` | A | unpriced | 9 | medicine, consultation, clinicMandatoryFee, certificate, localTransfer, internationalTransport, japanLocalTransport, lodging, taxAndPaymentFee |
| `okayama_ouji_kurashiki` | A | unpriced | 9 | medicine, clinicMandatoryFee, certificate, delivery, localTransfer, internationalTransport, koreaLocalTransport, japanLocalTransport, lodging |
| `tottori_sakuragi_hiezu` | A | unpriced | 9 | medicine, consultation, clinicMandatoryFee, certificate, localTransfer, internationalTransport, japanLocalTransport, lodging, taxAndPaymentFee |
| `auravita` | A | partial | 8 | clinicMandatoryFee, certificate, delivery, localTransfer, internationalTransport, koreaLocalTransport, japanLocalTransport, lodging |
| `kireipas_online` | A | partial | 8 | clinicMandatoryFee, certificate, delivery, localTransfer, internationalTransport, koreaLocalTransport, japanLocalTransport, lodging |
| `koyomi_clinic` | A | partial | 8 | clinicMandatoryFee, certificate, delivery, localTransfer, internationalTransport, koreaLocalTransport, japanLocalTransport, lodging |
| `mankuri` | A | partial | 8 | clinicMandatoryFee, certificate, delivery, localTransfer, internationalTransport, koreaLocalTransport, japanLocalTransport, lodging |
| `nagasaki_sasa_central` | A | partial | 8 | consultation, clinicMandatoryFee, certificate, localTransfer, internationalTransport, japanLocalTransport, lodging, taxAndPaymentFee |
| `no_name_beauty` | A | partial | 8 | clinicMandatoryFee, certificate, delivery, localTransfer, internationalTransport, koreaLocalTransport, japanLocalTransport, lodging |
| `skinlab_tokyo` | A | partial | 8 | consultation, clinicMandatoryFee, delivery, localTransfer, internationalTransport, koreaLocalTransport, japanLocalTransport, lodging |
| `aomori_red_maple` | A | unpriced | 8 | medicine, consultation, clinicMandatoryFee, certificate, localTransfer, internationalTransport, japanLocalTransport, lodging |
| `aurelia_online` | A | unpriced | 8 | medicine, clinicMandatoryFee, delivery, localTransfer, internationalTransport, koreaLocalTransport, japanLocalTransport, lodging |
| `chiba_naika_zaitaku` | A | unpriced | 8 | medicine, clinicMandatoryFee, certificate, localTransfer, internationalTransport, koreaLocalTransport, japanLocalTransport, lodging |

## 8. 참고 — 상태 어휘

- 기능① `evidenceStatus`: consistent / conflicting / single_source / unverified / not_checked. Pickle 단독 제출이므로 확인값은 single_source, 공식 근거 없음은 unverified, 미조사는 not_checked, 근거 충돌은 conflicting.
- 기능② `status`: complete / partial / unpriced. `verificationStatus`: official / derived / pickle_recorded / pickle_cost_backfill / listing_observed / estimated / included / not_applicable / unverified.
- 기능③ `verdict`: feasible / conditional / pending / infeasible. `arithmeticFeasible`(산술)과 `actuallyBookable`(예약 확인, 전건 unverified) 분리.
- 기능④ `verificationStatus`: listing_observed / official_listed / official_listed_conflicting / official_published / promo_advertised / historical / derived_from_official / pickle_recorded / unverified. `finalPrice` 전건 null.


## 9. 2026-12-28 보완 재검증 결과 (PR #34 후속 — 변경 전후·해결/잔존)

### 9-1. §2-2 내부 불일치 4건 — 해결 (공식 가격표 기준)

| clinicId | 항목 | 기존 값 | 보완 값 | 판정 | 근거 |
|---|---|---:|---:|---|---|
| `kyoto_ginza_biyo` | C 약값 | 398,320 | **209,400** | derived(공식 4본 세트 산술) | 공식 가격표: 10mg 4本セット ¥59,800 + 12.5mg 4本セット ¥74,800×2. 기존 398,320은 제3자 칼럼 1본 정가(29,980/34,800)×4 |
| `niigata_shimura_skin` | A 약값 | 171,600 | **137,280** | official(한국 방문객 12펜) | 공식 한국어 방문객 페이지 7.5mg 12펜 ¥137,280(20% 할인, 세금 포함) |
| `niigata_shimura_skin` | B 약값 | 224,400 | **179,520** | official(한국 방문객 12펜) | 공식 한국어 방문객 페이지 10mg 12펜 ¥179,520 |
| `online_megacli` | A 약값 | 84,840 | **76,870** | official(공식 90일) | 메가クリ 공식 90日 ¥76,870(세금·진찰료 포함, 쿨배송 ¥2,200 별도) |

### 9-2. §2-3 숙박비 불일치 23곳 — 원인 확인·분리 제안(전수 30곳 중 23곳)

- 원인: `costBreakdown.lodging.extraTransferYen`(숙소↔클리닉 왕복 **추정**)이 `costTotals.*.lodgingYen`에 합산(amount + extra = lodgingYen). 218곳 전수에서 필드 보유 30곳 중 값>0 23곳(GPT 지적 23건과 일치)·0원 7곳(불일치 없음).
- 분리: `costBreakdown.clinicLocalTransfer` / `costTotals.A·B·C.clinicLocalTransferYen` 선택 필드 제안. 기존 `lodging.extraTransferYen`은 삭제하지 않고 유지. 금액은 공식 요금표가 아닌 추정이므로 `estimated` 유지.
- `japanLocalTransport`(공항↔도시 중심)와 구간이 달라 중복 없음(23/23) — JLT 주석 "최종 도착역→병원 지하철·도보 비용은 별도(미포함)". `pickupTransfer=0`(대면 수령)와도 별개.
- 상세: `supplement-2026-12-28/lodging-transfer-recheck.json`.

### 9-3. 해결된 일반화 오류 — MIL 클리닉

- 기존 `trip-feasibility` mill_clinic_osaka 2 시나리오 `infeasible`("비거주 여행객 처방 불가·운영 중단 기록: unavailable") → 공식 방문객 페이지 확인 후 `feasible`(산술·외국인 가능)로 정정. `actuallyBookable=unverified` 유지.
- 두 수령 경로를 완전히 분리: 경로 1 방문 진료·당일 수령 / 경로 2 출국 전 온라인 진료·호텔 냉장 배송. 상세: `supplement-2026-12-28/mil-clinic-paths.json`.
- **v1.1 후속 정정(2026-12-28 11:02 KST)**: 1박 2건(`mill_clinic_osaka__1_night`·`slim_clinic__1_night`)은 참조 코리도어의 2027-03-03 귀국편 시각 미확인으로 `pending` 정정(arithmeticFeasible=null). 당일치기 2건만 `feasible` 유지 — §10 참조.

### 9-4. 잔존 미확인·상충 (2026-12-28 기준)

| 항목 | 상태 | 내용 |
|---|---|---|
| `slim_clinic` 처방증명서 필수 여부 | **conflicting 유지** | 공식 FAQ(업데이트 2026-12-20) "모든 분 필수·예약 시 뺄 수 없음" ↔ 2026-12-16 현장 문진표 "원칙 발행, 불필요 시 스태프에게 말씀" + 별도 ¥3,300 결제 경험. 현장 선택 가능 여부 공식 웹 근거 없음. 증명서 포함(100,500/114,900/143,900)과 제외 가능 시나리오(97,200/111,600/140,600) 분리 기록, 기본 최저가 자동 포함 안 함. |
| MIL 홋카이도·오키나와 호텔 배송 | conflicting | 한국어·일본어 방문객 페이지: 전국 가능 +¥1,500/포장 ↔ 일반 LP 영문: excl. Okinawa & Hokkaido |
| 23곳 clinicLocalTransfer 금액 | estimated | 숙박 백필의 추정값 — 공식 교통요금표·경로 미확인. official 승격 안 함. |
| kyoto_ginza_biyo 외국인 방문객 처방 가능 여부 | unconfirmed | 공식 가격표에 미기재 |
| kyoto 초진료 ¥50,000 이상 시 무료 표기 | 불명확 | "※¥50,000-以上会計の場合 カウンセリング料 無料 診察料" 원문 해석 확인 필요 |
| MIL 예약 슬롯·현재 재고·실제 처방 승인 | unverified | 12/22 기준 2/2까지 만석(비공식), 2/15~3/3 예약 가능 여부·재고 미확인 |
| 병원별 6상태(actuallyBookable 등) | unverified | 218곳 전부 `actuallyBookable=unverified`, `complete` 시나리오 0건 → 최저가 순위 없음 (`supplement-2026-12-28/clinic-availability-status.json`) |
| shimura 12.5mg 가격 | 미기재 | 공식 한국 방문객·일반 일본 가격표 모두 10mg까지 — C 시나리오 약값 미확인 유지(12.5mg 이상 가격·처방 조건 미공개) |
| shimura 12펜 처방 보장 | unconfirmed | 12펜 가격표는 게시되나 담당 의사 판단에 따라 체류 기간 필요량만 처방될 수 있음 — 보장 아님 |
| shimura 재고·호텔 배송 | unverified | 공식 페이지에 재고·호텔 배송 언급 없음. 클리닉 당일 수령만 공식 확인 |
| megacli 12.5mg 1펜 | 미기재 | 공식 30日(4본) ¥45,350만 게시(÷4 비정수) → 1펜 미확인 유지 |

## 10. 2026-12-28 v1.1 후속 보완 결과 (잔여 오류 수정·최종 보완 검증)

- 지시: 「PR #34 잔여 오류 수정·최종 보완 검증 지시 v1.1」 · 확인 시각 2026-12-28 10:57~11:02 KST · 상세 `supplement-2026-12-28-followup/issue-resolution.json`·`followup-summary.md`.
- **① 1박 feasible 오류 정정**: `clinic|mill_clinic_osaka__1_night`·`clinic|slim_clinic__1_night`의 verdict `feasible`→`pending`, arithmeticFeasible `true`→`null`, blockers `[]`→`["귀국편 출발·도착 시각 미확인"]`. 참조 코리도어 `corr-flight-icn-kix-20270302-0303-1night-jinair1450`의 2027-03-03 귀국편 시각이 null(검색 목록에 결합 귀국편 편명·시각 없음)이라 산술 판정 불가. 436 시나리오·31 코리도어 일관성 검사 → 귀국 시각 없는 `feasible` 0건 PASS. 집계 pending 316·conditional 98·infeasible 20·feasible 2.
- **② Shimura 외국인 이용 상태 정렬**: `niigata_shimura_skin` — 한국 여행객 진료 신청 가능 `true`(4F1-01715), 비거주자 처방 `eligible`(4F1-01716, 의사 판단 조건), 한국어 지원 `true`(4F1-01717), 12펜 처방 보장 `unconfirmed`(4F1-01719), 12.5mg 이상 가격·처방 조건 미공개(4F1-01711~01714, unverified 유지), 재고 `unverified`(4F1-01720), 클리닉 당일 수령 `true`·`pickupStatus=clinic_pickup`(4F1-01723), 호텔 배송 `unverified`(4F1-01724), 배송비 `送料無料`(4F1-01725, 일반 일본 가격표 공식 표기), `prescriptionStatus=doctor_decides`, 예약 방법 공식 웹 예약 폼(4F1-01721). 공식 근거: shimuraskinclinic.jp/beauty/diet/GLP1KOREA.html · /reservation/ · /price/diet-ladysthinhair.html.
- **③ MIL 비용 분리**: cost-gaps MIL A/B/C delivery(0엔)는 `pickupPathId: "clinic_pickup"` 전용, 호텔 배송비(6박스 이하 ¥2,200·7박스 이상 ¥3,300·홋카이도/오키나와 +¥1,500 conflicting)는 별도 경로로 미포함. localTransfer도 경로 1 전용(경로 2 병원 왕복 이동비 미적용). 합산·중복 계산 0건 PASS.
- **④ 미해결 5항목**: kyoto_ginza_biyo(외국인 조건 unconfirmed·¥50,000 문구 불명확), mill_clinic_osaka(슬롯·재고 미확인·의사 판단), ecru_clinic_kyoto(채혈 ¥3,300↔¥5,500 conflicting), baba_totalcare(10mg+ 日↔韓 conflicting), panstar_miracle(도크 종료 3/2↔3/3 conflicting·infeasible) — 새 공식 근거 없어 수정 0건(기존 상태 보존).
- 기존 30개 핵심 보완 대상(A~E) 재변경 0건 · `complete` 0곳 · `lowestCostRanking` null · `finalPrice` 전건 null 유지.
