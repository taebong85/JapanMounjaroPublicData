# GPT 독립 조사팀 — 4대 기능 데이터 보강 감사

- 회차 ID: `2026-12-29-4features-data-boost-01`
- 실행 유형: 1회성 독립 조사·검증 (반복 실행 아님)
- 조사 기간: 2027-02-15 ~ 2027-03-03
- checkedAt: 2026-12-29T21:23:43+09:00
- 기준 PublicData main: `e3be136f9a78e72d9efa32b39d8593451c89623d`
- manifest generatedAt: 2026-12-29T18:17:20+09:00 (병원 218 / routes 73)

## 1. 결과 요약

| 기능 | 대상 | 결과 |
|---|---:|---|
| F1 | normalized 15쌍 | 숫자 일치 15, checkedAt 포함 exact-key 0, 동일 조건 충돌 0 |
| F2 | 171 cost rows | 금액/범위 차이 20, 비교불가 38, 양측 미산출 57, 숫자 일치 50, 격리 6 |
| F3 | trip 15쌍 + corridor 11개 | 15쌍 모두 비교불가·미확인; 실제 좌석 확인 0 |
| F4 | stage 10개 + GPT 8개 | checkout/final/actual 확인 0; 중복 stage 0 |

공식 URL 15개를 확인 대상으로 열었다. 12개는 공식 원문 본문·표를 확인했고, 고려훼리는 공식 검색 결과만 가능, 팬스타는 공식 일정 페이지에서 조사기간 세부 시간표가 표시되지 않았으며, 부관훼리는 직접 접근에 실패했다. 항공·선박·병원 예약이나 결제, 개인정보 입력은 하지 않았다.

## 2. F1 — 15개 crosswalk 재검증

| 병원/지점 | 플랜 | Pickle/Muse 가격 | Pickle basis | Muse basis |
|---|---|---:|---|---|
| baba_totalcare | A 7.5mg/12pens | ¥72,000 / ¥72,000 | derived_2pen_box_x6 | derived_total_from_official_and_listing |
| ckk_online | A 7.5mg/12pens | ¥64,500 / ¥64,500 | official_12pen_package | derived_total_from_official_and_listing |
| ckk_online | B 10mg/12pens | ¥82,500 / ¥82,500 | official_12pen_package | derived_total_from_official_and_listing |
| ckk_online | C 10mg4+12.5mg8 | ¥93,500 / ¥93,500 | derived_mixed_components | derived_total_from_official_and_listing |
| lpc_tenjin | A 7.5mg/12pens | ¥81,000 / ¥81,000 | derived_4pen_x3 | derived_total_from_official_and_listing |
| lpc_tenjin | B 10mg/12pens | ¥99,000 / ¥99,000 | derived_4pen_x3 | derived_total_from_official_and_listing |
| marugoto_beauty | A 7.5mg/12pens | ¥70,500 / ¥70,500 | official_12pen_price | derived_total_from_official_and_listing |
| marugoto_beauty | B 10mg/12pens | ¥92,500 / ¥92,500 | official_12pen_price | derived_total_from_official_and_listing |
| marugoto_beauty | C 10mg4+12.5mg8 | ¥114,500 / ¥114,500 | derived_component_sum | derived_component_sum |
| mill_clinic_osaka | A 7.5mg/12pens | ¥88,000 / ¥88,000 | official_6box_12pen_visitor_price | derived_total_from_official_and_listing |
| mill_clinic_osaka | C 10mg4+12.5mg8 | ¥146,000 / ¥146,000 | derived_mixed_visitor_box_prices | derived_total_from_official_and_listing |
| slim_clinic@slim_nagoya | B 10mg/12pens | ¥111,600 / ¥111,600 | derived_4pen_x3 | derived_total_from_official_and_listing |
| slim_clinic@slim_nagoya | C 10mg4+12.5mg8 | ¥140,600 / ¥140,600 | derived_mixed_components | derived_total_from_official_and_listing |
| slim_clinic@slim_osaka | B 10mg/12pens | ¥111,600 / ¥111,600 | derived_4pen_x3 | derived_total_from_official_and_listing |
| slim_clinic@slim_osaka | C 10mg4+12.5mg8 | ¥140,600 / ¥140,600 | derived_mixed_components | derived_total_from_official_and_listing |

15쌍의 금액은 숫자상 같지만 priceBasis와 checkedAt, 원문 URL/적용 범위가 다르다. 따라서 numeric match만으로 consistent로 올리지 않았다. checkedAt을 exact-key에 포함하면 일치쌍은 0이다.

공식 원문 주요 확인:
- CKK: 7.5mg 12펜 ¥64,500, 10mg 12펜 ¥82,500, 냉장배송 ¥2,000. 10mg4+12.5mg8의 plan C 공식 package는 게시되지 않았다.
- Lapis Tenjin: 4펜/4주 7.5mg ¥27,000, 10mg ¥33,000, 비거주자 초진 ¥4,000. 12펜 합계는 월 4펜×3 산술환산이다.
- Marugoto: A/B 공식 12펜가가 있지만 C의 10mg4+12.5mg8 혼합 3개월 package는 확인되지 않았다. 게시된 10mg2+12.5mg2 세트와 다르다.
- MIL Osaka: 외국인용 12펜 7.5mg ¥88,000, 10mg ¥118,000. 실제 처방 수량은 의사 승인과 재고에 달렸다.
- Baba: 7.5mg 2펜 ¥12,000 및 초진 ¥2,200. 12펜은 2펜 박스×6 산술환산이며 공식 12펜 패키지가 아니다.

## 3. F2 — 우선 amount/scope 차이 20개

| 유형 | 건수 | 원인 |
|---|---:|---|
| 국제운임 | 9 | 날짜·도시·편명·귀국시각·검색 snapshot 불일치 |
| 한국 국내 이동 | 9 | 서울 도심/서울역 기준과 자택↔공항 구간 범위 불일치 |
| 일본 현지 이동 | 2 | KIX–난바 오사카 이동비가 나고야 지점에 연결됨 |

동일 조건 가격충돌은 0건이다. 후쿠오카 운임 후보의 Pickle URL은 김포–오사카 검색주소인데 메모에는 후쿠오카로 적혀 있어 동일 예약 증거가 아니다. 오사카 후보는 Pickle 귀국 18:00, Muse 귀국 18:10으로 다르며 Peach 공식 MM709는 18:10–20:15이다. KIX–난바 이동비를 나고야 지점에 배정하지 않는다.

38개 비교불가 구성: 증명서 6, 배송 8, localTransfer 3, 숙박 9, 국제운임 6, 한국 국내 이동 6.
57개 양측 미산출 구성: 필수 병원 수수료 15, 세금/결제 수수료 15, 일본 현지 이동 6, 병원/수령지 이동 12, 숙박 6, 증명서 3.

GPT 비용 90행 중 필수 63행에서 근거가 확인된 것은 5행, 미확인은 58행이다. 선택 27행도 모두 미확인이다. verified 5개는 CKK A/B 약값과 Baba A/B/C 초진료 ¥2,200뿐이다. complete 총비용 후보는 0개다.

## 4. F3 — 왕복·배송·지점 비교 15쌍

| 기존 분류 | 건수 | 감사 판정 |
|---|---:|---|
| legacy vs dated listing | 3 | 귀국편 시각이 없어 같은 왕복으로 비교 불가 |
| 배송 목적지 미확인 | 6 | Tokyo 소재지와 Tsushima 배송 목적지는 별개 |
| 같은 도시의 다른 여정 | 4 | KIX 귀국 18:00 vs 18:10 등 항공편/시간 불일치 |
| 지점 위치 불일치 | 2 | Osaka/KIX 경로를 Nagoya 지점에 적용하면 안 됨 |

11개 corridor 중 공개 운항표 정보 7개, 날짜·요일 패턴이 일치한 2개(Camellia 2/16→2/17, Duwon 2/18→2/20), 실제 좌석/checkout 확인 0개, end-to-end feasible 0개다.

| corridor | 왕복 시간/편 | 상태 |
|---|---|---|
| ICN-KIX 2027-03-03 | Peach MM712 07:30-09:15; return: Peach MM709 18:10-20:15 | published_schedule_only |
| GMP-KIX | MM736 11:20-13:05 / MM738 13:10-14:55; return: MM735 08:30-10:30 / MM737 10:20-12:20 / MM739 14:10-16:10 / MM743 16:00-18:00 | timetable_only_days_unverified |
| ICN-NRT | MM642 12:40-15:15; return: MM641 08:30-11:50 | same_day_roundtrip_not_possible |
| ICN-HND | MM808 22:50-00:55(+1); return: MM809 02:10-04:40 | timetable_only_days_unverified |
| GMP-NGO | MM764 11:10-13:00 / MM768 17:15-19:05; return: MM763 08:05-10:20 / MM767 14:10-16:25 | timetable_only_days_unverified |
| ICN-FUK 2027-03-03 | 06:30-07:55 or 06:55-08:15 listing; return: not confirmed | pending |
| Busan-Hakata Camellia 2027-02-16/17 | 22:30-07:30(+1); return: 12:30-18:30 | official_search_result_only_seats_unverified |
| Busan-Shimonoseki Pukwan 2027-02-17/18 | 21:00-08:00(+1); return: 19:45-08:00(+1) | pending_2027_feb_surcharge_and_booking |
| Busan-Tsushima 2027-02-16 | existing record 08:40-10:00; return: existing record 16:40-18:00 | date_direction_and_roundtrip_fare_pending |
| Busan-Osaka PanStar | not confirmed; return: not confirmed | previous drydock/resumption not revalidated |
| Donghae-Sakaiminato 2027-02-18/20 | Thu 17:30; return: Sat 18:00(+1) | official timetable and KRW322620 fare; seats/checkout unverified |

- Peach ICN–KIX MM712 07:30–09:15, KIX–ICN MM709 18:10–20:15. 기존 18:00은 공식 시간과 불일치.
- Peach ICN–NRT는 outbound 12:40–15:15, return 08:30–11:50이므로 당일 왕복 불가.
- 두원상선 동해–사카이미나토 왕복 이코노미 공시액 ₩322,620(기본 ₩200,000 + 유류 ₩90,000 + 터미널 ₩32,620). 서울–동해 이동은 별도.
- Koyomi는 해외 방문객 최대 1개월 처방을 공지했다. 주문은 12/14 재개됐지만 쓰시마 배송은 계속 중단이다.
- PanStar의 과거 도크 기간 및 3/3 재개 주장은 현재 공식 일정 페이지에서 재확인하지 못해 pending.
- Pukwan 2월 필수 수수료·좌석, 쓰시마 2/16 왕복편·운임은 미확인이다.

## 5. F4 — 기존 가격 단계 10개 audit

| 기존 ID | 광고/게시 관측액 | 감사 결론 |
|---|---:|---|
| muse-2026-12-28-0930-ckk_online-planA | KRW 768,915 | unverified_total: CKK official 12pen medicine ¥64,500 + refrigerated shipping ¥2,000; KRW total/route components not reproduced. |
| muse-2026-12-28-0930-ckk_online-planB | KRW 917,316 | unverified_total: CKK official 12pen medicine ¥82,500 + refrigerated shipping ¥2,000; KRW total not reproduced. |
| muse-2026-12-28-0930-lpc_tenjin-planA | KRW 1,007,158 | not_comparable: 4 pens×3 arithmetic plus nonresident initial consultation ¥4,000; not official 12pen pack. |
| muse-2026-12-28-0930-mill_clinic_osaka-planA | KRW 1,056,410 | unverified_total: MIL official foreign visitor 12pen 7.5mg price ¥88,000; total not reproduced. |
| muse-2026-12-28-0930-marugoto_beauty-planC | KRW 1,164,651 | not_comparable: components sum ¥114,500; exact C 10mg4+12.5mg8 three-month pack not published. |
| 4F4-0031 | KRW 372,510 | schedule_only_booking_unverified: Camellia official search-result timetable only; direct page/seat/checkout not confirmed. |
| 4F4-0032 | KRW 309,812 | unverified_current_fare: Pukwan 2027 February mandatory fees and seats not confirmed. |
| 4F4-0033 | KRW 156,000 | promo_unverified: Promotional fare; live seats/mandatory fees/checkout not verified. |
| 4F4-0035 | null | pending_roundtrip: Tsushima one-way price only; dated return fare and booking unresolved. |
| 4F4-0036 | KRW 322,620 | official_fare_published_checkout_unverified: Duwon official fare/schedule published; no checkout/seat evidence. |

GPT 기존 F4 8행은 advertised_only 4, derived_not_official_package 2, unpriced 2이며 checkout/final/actual은 모두 null이다. 결제증거가 없으므로 finalPrice/actualExpense는 null로 유지한다. 기존 price stage 행을 복제해 중복 생성하지 않았다.

## 6. GPT 원본 관찰 재검증

- F1 observations: 14
- F2 cost components: 90 (필수 63, 그중 verified 5 / unverified 58)
- F3 scenarios: 12 (pending 9, infeasible 3); 12행 모두 최상위 sourceUrl/checkedAt 누락, 실제 bookability unverified
- F4 price stages: 8

## 7. 보존·데이터 무결성·개인정보

GPT 전용 `data/archive/chatgpt/part-08.json`에 researchHistory 1건과 sourceHistory 15건을 append했다. 기존 archive part는 덮어쓰지 않았다. 신규 archive 파일은 17,853 bytes이며 SHA-256 `0d36585d83236ca95092d776a11412c62bf7aee8a7635a6bdd590a2b2bfbbcaf`; 표준 `abc` 테스트 벡터 통과 후 계산했다. manifest는 fileCount 58, totalBytes 17,600,604로 갱신했다.

예약번호, PIN, 개인 연락처, 진료기록, 영수증, 결제정보, API key/token은 공개 저장소에 저장하지 않았다. CI는 실행하지 않았으며 PASS로 주장하지 않는다.

Pickle/Muse namespace, canonical data, main, 앱/loader/UI, APK는 수정하지 않았다. 최종 채택·통합·main 병합·앱 반영은 총괄 승인 사항으로 남긴다.


## 부록 A — F2 우선 20개 개별 감사

| 시나리오 | 비용유형 | Pickle 관측 | Muse 관측 | 감사 blocker |
|---|---|---:|---:|---|
| baba_totalcare|A | internationalTransport | 293500 KRW | 290388 KRW | Route/date/flight/listing URL or return segment mismatch |
| baba_totalcare|A | koreaLocalTransport | 12600 KRW | 11700 KRW | Origin and included local transit segments not normalized |
| lpc_tenjin|A | internationalTransport | 293500 KRW | 290388 KRW | Route/date/flight/listing URL or return segment mismatch |
| lpc_tenjin|A | koreaLocalTransport | 12600 KRW | 11700 KRW | Origin and included local transit segments not normalized |
| lpc_tenjin|B | internationalTransport | 293500 KRW | 290388 KRW | Route/date/flight/listing URL or return segment mismatch |
| lpc_tenjin|B | koreaLocalTransport | 12600 KRW | 11700 KRW | Origin and included local transit segments not normalized |
| mill_clinic_osaka|A | internationalTransport | 268200 KRW | 303200 KRW | Route/date/flight/listing URL or return segment mismatch |
| mill_clinic_osaka|A | koreaLocalTransport | 12600 KRW | 11700 KRW | Origin and included local transit segments not normalized |
| mill_clinic_osaka|C | internationalTransport | 268200 KRW | 303200 KRW | Route/date/flight/listing URL or return segment mismatch |
| mill_clinic_osaka|C | koreaLocalTransport | 12600 KRW | 11700 KRW | Origin and included local transit segments not normalized |
| slim_clinic@slim_nagoya|B | internationalTransport | 268200 KRW | 250300 KRW | Route/date/flight/listing URL or return segment mismatch |
| slim_clinic@slim_nagoya|B | japanLocalTransport | 1940 JPY | 1960 JPY | KIX-Nankai Osaka transport was assigned to Nagoya branch |
| slim_clinic@slim_nagoya|B | koreaLocalTransport | 12600 KRW | 11700 KRW | Origin and included local transit segments not normalized |
| slim_clinic@slim_nagoya|C | internationalTransport | 268200 KRW | 250300 KRW | Route/date/flight/listing URL or return segment mismatch |
| slim_clinic@slim_nagoya|C | japanLocalTransport | 1940 JPY | 1960 JPY | KIX-Nankai Osaka transport was assigned to Nagoya branch |
| slim_clinic@slim_nagoya|C | koreaLocalTransport | 12600 KRW | 11700 KRW | Origin and included local transit segments not normalized |
| slim_clinic@slim_osaka|B | internationalTransport | 268200 KRW | 303200 KRW | Route/date/flight/listing URL or return segment mismatch |
| slim_clinic@slim_osaka|B | koreaLocalTransport | 12600 KRW | 11700 KRW | Origin and included local transit segments not normalized |
| slim_clinic@slim_osaka|C | internationalTransport | 268200 KRW | 303200 KRW | Route/date/flight/listing URL or return segment mismatch |
| slim_clinic@slim_osaka|C | koreaLocalTransport | 12600 KRW | 11700 KRW | Origin and included local transit segments not normalized |

20개 모두 동일 예약·동일 출발지·동일 날짜·동일 구간이라고 입증되지 않았다. 따라서 금액차이로 최종 최저가 순위를 조정하지 않는다.

## 부록 B — F3 trip crosswalk 15개 개별 감사

| 시나리오 | 기존 상태 | Pickle 도시/관문 | Muse 진료도시/배송지 | blocker |
|---|---|---|---|---|
| baba_totalcare|A | same_city_legacy_vs_dated_listing | 후쿠오카/FUK | ?/? | Muse route is 2026-12-25 carry-forward without confirmed return time; Pickle uses a 2027-03-03 dated listing with missing return time. Not the same booked round trip. |
| ckk_online|A | delivery_destination_unverified | 도쿄/NRT | Tokyo/Tsushima | Muse's candidate destination is Tsushima, not provider location. Pickle city travel evidence does not prove delivery/pickup at Tsushima. |
| ckk_online|B | delivery_destination_unverified | 도쿄/NRT | Tokyo/Tsushima | Muse's candidate destination is Tsushima, not provider location. Pickle city travel evidence does not prove delivery/pickup at Tsushima. |
| ckk_online|C | delivery_destination_unverified | 도쿄/NRT | Tokyo/Tsushima | Muse's candidate destination is Tsushima, not provider location. Pickle city travel evidence does not prove delivery/pickup at Tsushima. |
| lpc_tenjin|A | same_city_legacy_vs_dated_listing | 후쿠오카/FUK | ?/? | Muse route is 2026-12-25 carry-forward without confirmed return time; Pickle uses a 2027-03-03 dated listing with missing return time. Not the same booked round trip. |
| lpc_tenjin|B | same_city_legacy_vs_dated_listing | 후쿠오카/FUK | ?/? | Muse route is 2026-12-25 carry-forward without confirmed return time; Pickle uses a 2027-03-03 dated listing with missing return time. Not the same booked round trip. |
| marugoto_beauty|A | delivery_destination_unverified | 도쿄/NRT | Tokyo/Tsushima | Muse's candidate destination is Tsushima, not provider location. Pickle city travel evidence does not prove delivery/pickup at Tsushima. |
| marugoto_beauty|B | delivery_destination_unverified | 도쿄/NRT | Tokyo/Tsushima | Muse's candidate destination is Tsushima, not provider location. Pickle city travel evidence does not prove delivery/pickup at Tsushima. |
| marugoto_beauty|C | delivery_destination_unverified | 도쿄/NRT | Tokyo/Tsushima | Muse's candidate destination is Tsushima, not provider location. Pickle city travel evidence does not prove delivery/pickup at Tsushima. |
| mill_clinic_osaka|A | same_city_different_itinerary | 오사카/KIX | ?/? | Both relate to Osaka/KIX but return times/flight observations and price snapshots differ (e.g. Muse 18:10 vs Pickle 18:00). Separate itinerary records. |
| mill_clinic_osaka|C | same_city_different_itinerary | 오사카/KIX | ?/? | Both relate to Osaka/KIX but return times/flight observations and price snapshots differ (e.g. Muse 18:10 vs Pickle 18:00). Separate itinerary records. |
| slim_clinic@slim_nagoya|B | branch_location_mismatch | 오사카/KIX | ?/? | Pickle chain-level route is Osaka/KIX; Muse branch is Nagoya. Never transfer Osaka route evidence to Nagoya. |
| slim_clinic@slim_nagoya|C | branch_location_mismatch | 오사카/KIX | ?/? | Pickle chain-level route is Osaka/KIX; Muse branch is Nagoya. Never transfer Osaka route evidence to Nagoya. |
| slim_clinic@slim_osaka|B | same_city_different_itinerary | 오사카/KIX | ?/? | Both relate to Osaka/KIX but return times/flight observations and price snapshots differ (e.g. Muse 18:10 vs Pickle 18:00). Separate itinerary records. |
| slim_clinic@slim_osaka|C | same_city_different_itinerary | 오사카/KIX | ?/? | Both relate to Osaka/KIX but return times/flight observations and price snapshots differ (e.g. Muse 18:10 vs Pickle 18:00). Separate itinerary records. |
