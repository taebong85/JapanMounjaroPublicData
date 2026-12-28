# GPT 총괄 독립 대조 보고서 — Muse 4대 기능 v1.1 및 Pickle v1.1

작성: 2026-12-28
기준 main: `7219734e21d0f8b8f7ac88c0b70a671d478f5066`
Muse PR #38 head: `164e0af9867720425bcaf9929e344acaaed77e59`
Pickle PR #34 head: `22113b6556406688d805c295704dfc508540ec78`
GPT PR #37 branch: `chatgpt/four-feature-crossaudit-v1.1-20261228`
판정: **Muse 기존 조사·산식은 부분 승인. 잔여 정합성 수정 후 데이터 채택 심사. 현재 세 PR 모두 main 병합 보류.**

## 1. GitHub 제출물 확인

### Muse PR #38
- 상태: OPEN / MERGEABLE.
- base main: `7219734e21d0f8b8f7ac88c0b70a671d478f5066`.
- head: `164e0af9867720425bcaf9929e344acaaed77e59`.
- PR 변경 파일 10개.
- Muse manifest 등록 payload 9개. 9개 경로 모두 Git tree에 존재하고 manifest bytes와 Git tree bytes가 전부 일치.
- manifest totalBytes 207,501B = 9개 payload의 byte 합.
- manifest.fileCount=10인데 files.length=9이며 totalBytes에서는 manifest 자체가 제외됨. PR changed files 10개(9 payload + manifest)라는 의미로 보이나 Pickle manifest의 fileCount convention과 달라 명시적 통일 요청.
- reported totalRecords 267 = 45 + 165 + 15 + 15 + 15 + 10 + 2.

### Pickle PR #34 v1.1
- OPEN / MERGEABLE, main 대비 behind 0.
- head `22113b6556406688d805c295704dfc508540ec78`.
- 1박 귀국 시간 누락 feasible 2건을 pending으로 교정.
- Shimura 방문객 조건, MIL 직접수령·호텔배송 비용 경로 분리.
- complete clinic 0, lowestCostRanking=null, finalPrice 미확인 유지.

### GPT PR #37
- OPEN / MERGEABLE, main 대비 ahead 1 / behind 0.
- GPT archive part-01~10 및 기존 GPT 감사 보고서를 보존.
- 최신 main 기준 독립 감사 기록 유지.
- CI run/status는 확인되지 않았으므로 CI PASS로 간주하지 않음.

## 2. Muse v1.1 데이터 범위와 검증

| 자료 | 제출 건수 | 독립 확인 |
|---|---:|---|
| 병원 대조 레코드 | 45 | 15 시나리오 × 3 핵심 필드 |
| 비용 누락 레코드 | 165 | 15 시나리오 × 11 항목 |
| 시나리오 요약 | 15 | 15개 모두 partial |
| 여행 실행 판정 | 15 | feasible 0 |
| 가격 검증 | 15 | finalPrice 전부 null |
| 출처 | 10 | 기존 source/history 참조 |
| 변경 이력 | 2 | 환율 변경 + 전용 폴더 구조화 |

Coverage:
- 7개 clinicId, 15개 시나리오.
- 218개 병원 전수 자료가 아니며, 654개 시나리오 전체를 덮지 않는다.
- 보고서가 이 범위를 명시한 것은 적절하다.

중요: cross-check-records 45건은 Muse 자체의 관찰 레코드로 대부분 single_source다. 45건이 Pickle·Muse·GPT 3팀 간 대조 판정이 완료됐다는 뜻은 아니다. 최종 consistent/conflicting 판정은 GPT 총괄의 동일조건 매칭 단계에서 수행한다.

### 산식 검산
Muse scenario-summaries 15개 모두 아래 계산식으로 재계산했다.

`round(yenSubtotal × 8.2445) + fareKrw + koreaLocalKrw`

결과: **15/15 일치**.

8.2445는 Finnhub 시장 호가 유형이며 ECOS 공식 기준환율과 혼용하지 않는다. 항공·선박 운임 일부는 carry-forward 및 unverified이므로 계산 일치가 여행 총액 확정을 의미하지 않는다.

총액 상태 15개 전부 partial, complete 0, finalPrice null 유지가 타당하다. listedPrice/totalKrwExclCert는 확정 총비용이 아니라 일부 필수항목이 누락된 계산 소계이므로 앱 화면에서 확정 순위나 실제 결제액으로 표시하면 안 된다.

## 3. Pickle과 Muse 동일조건 가격 비교

공통 clinic/scenario에서 관찰된 대표 약값:

| Clinic | Scenario | Muse 약값 | Pickle 약값/상태 | GPT 총괄 판정 |
|---|---|---:|---:|---|
| Baba Total Care | A | ¥72,000 | ¥72,000 / derived | 값 일치, 박스 단위 환산 |
| Lapis Tenjin | A | ¥81,000 | ¥81,000 / derived | 값 일치, 공식 4펜×3 |
| Lapis Tenjin | B | ¥99,000 | ¥99,000 / derived | 값 일치, 공식 4펜×3 |
| MIL Osaka | A | ¥88,000 | ¥88,000 / official | 값 일치 |
| MIL Osaka | B | ¥118,000 | ¥118,000 / official | 값 일치 |
| MIL Osaka | C | ¥146,000 | ¥146,000 / derived | 값 일치, 혼합 산식 |
| CKK Online | A | ¥64,500 | ¥64,500 / official | 값 일치, 공식 12펜 |
| CKK Online | B | ¥82,500 | ¥82,500 / official | 값 일치, 공식 12펜 |
| CKK Online | C | ¥93,500 | ¥93,500 / derived | 값 일치, 혼합 구성 파생 |
| Marugoto | A | ¥70,500 | ¥70,500 / pickle_cost_backfill | 공식 페이지에서 12펜 가격 재확인 |
| Marugoto | B | ¥92,500 | ¥92,500 / pickle_cost_backfill | 공식 페이지에서 12펜 가격 재확인 |
| Marugoto | C | ¥114,500 | ¥114,500 / pickle_cost_backfill | 금액은 공식 구성가 합산과 일치, derived로 유형 명시 필요 |
| Slim Nagoya / Osaka | B/C | ¥111,600 / ¥140,600 | chain-level `slim_clinic` 자료와 대조 필요 | 공통 사업자 ID 및 지점 구분 필요 |

### Marugoto 공식 가격 근거
공식 페이지는 2026-08-01 가격표를 표시한다.
- 7.5mg 3개월(12펜): ¥70,500.
- 10mg 3개월(12펜): ¥92,500.
- 10mg 4펜: ¥36,000.
- 12.5mg 8펜: ¥78,500.
- C = ¥36,000 + ¥78,500 = ¥114,500.

따라서 C 금액 자체는 공식 구성가격 합산과 맞지만, 12펜 단일 혼합 상품이 그대로 게시된 것은 아니다. `packageType=derived_component_sum`과 계산식을 보존해야 한다.
Official source: https://marugotoclinic.jp/beauty.html

## 4. 여행 실행 가능성 대조

Pickle:
- 436 clinic scenarios / 31 corridors.
- pending 316 / conditional 98 / infeasible 20 / feasible 2.
- 귀국편 출발·도착 시각 없는 feasible 0건.

Muse:
- 15개 선택 시나리오.
- feasible 0.
- 모든 레코드에서 returnTimeConfirmed=false.
- 항공·선박 운임은 상당수가 2026-12-25~27 carry-forward, 최종 결제 미확인.
- 2개 Slim Nagoya 시나리오(B/C)는 infeasible이지만 귀국편 시각 미확인 상태이고 명확한 불가능 증거가 레코드에 없다. 이는 infeasible이 아니라 pending 또는 조건부 정보 부족으로 다뤄야 한다.

Pickle의 오사카 3월 3일 당일치기 2건과 Muse의 오사카 당일치기 시나리오는 비행편·운임·확인 시점이 동일하지 않으므로 같은 corridor라고 간주해 verdict만 비교하면 안 된다. 출국편·귀국편·운임·확인 시각을 분리한 뒤 route-level join을 수행한다.

## 5. 온라인 진료기관과 쓰시마 수령 경로 분리

### CKK ONLINE CLINIC
공식 안내는 CKK ONLINE CLINIC이 도쿄 분쿄구 소재 의료기관이 운영하는 온라인 진료 서비스라고 설명한다. 즉 쓰시마는 clinicCity가 아니라, 확인이 필요하다면 배송·우편국·영업소 픽업 목적지일 수 있다.
- Clinic guide: https://ckk-onlineclinic.tokyo/?page_id=13
- 온라인 서비스 및 운영 주체: 도쿄 분쿄구, 에미 클리닉 도다이마에.
- 요금표: https://ckk-onlineclinic.tokyo/?page_id=16
- 마운자로 냉장배송 기본 ¥2,000.
- 홋카이도·오키나와·원거리 섬 배송 ¥3,500.
- 원거리 섬 조건에서 쓰시마는 제외된다고 공식 요금표가 명시.

따라서 Muse의 `linkedClinicCities=["Tsushima"]` 및 `arrivalToClinic/localTransportJapan=¥3,500`은 실제 교통 경로인지 배송료인지 구분되지 않는다. 3,500엔이 쓰시마 교통비라면 별도 교통 출처가 필요하다. 배송료라면 원거리 섬 요금 3,500엔을 쓰시마에 적용하지 않는다.

### Marugoto
공식 페이지는 의료법인 소재지를 도쿄 시나가와로 표시하고 온라인 진료 및 배송 서비스를 안내한다.
- https://marugotoclinic.jp/beauty.html

따라서 쓰시마는 clinicCity가 아니라 실제 배송지·수령 후보인지 별도 필드로 관리해야 한다. 비거주 외국인 진료, 호텔 배송, 우체국/영업소 수령, 냉장 수령 가능 여부가 확인되기 전까지는 unverified로 유지한다.

## 6. Slim Clinic 사업자 및 지점 정규화
Pickle canonical data는 chain-level `slim_clinic` 한 레코드로 관리하고, Muse는 `slim_nagoya`, `slim_osaka`로 지점을 분리했다.

이 두 구조는 중복 데이터가 아니라 동일 사업자의 지점별 route/price/booking 정보로 연결해야 한다.
- `clinicId`: 기존 Muse branch id 보존.
- `canonicalProviderId`: `slim_clinic`.
- `branchId` 및 branch location: Nagoya / Osaka.
- 사업자 수 및 최저가 후보 중복 집계 금지.
- 지점별 실제 가격·진료 여부·진료시간은 별도로 유지.

## 7. PR #38에 전달한 5개 국소 수정
2026-12-28, GPT 총괄은 PR #38에 아래 사항만 기존 PR에서 보완하도록 댓글을 남겼다.
1. Slim Nagoya B/C infeasible 판정의 증거 보강 또는 pending 정정.
2. CKK/Marugoto의 실제 clinic/provider location과 Tsushima delivery/pickup destination 분리.
3. CKK ¥3,500 local transit 값의 실제 출처 확인 및 배송료와 혼동 금지.
4. Slim Nagoya/Osaka의 canonicalProviderId와 branch mapping.
5. manifest.fileCount 의미를 payload file count와 PR total files로 구분.

이미 완료된 Muse 15개 산식, 원본 15개 시나리오, 45/165 자료는 재조사하지 말고 이 항목만 반영한다.

## 8. 최종 총괄 판단

- Muse v1.1은 기존 15개 결과 복원 및 구조화에 성공했다.
- 15/15 산식 검산 통과, total partial, finalPrice null 유지.
- Pickle과 겹치는 주요 A/B/C 약값은 대체로 일치하며, 공식 페이지 재확인으로 Marugoto의 A/B/C 구성가격 근거가 보강됐다.
- 여행 일정은 미검증 운임·귀국시간·실제 수령 조건이 남아 있어 어느 팀도 완전 여행 실행 가능 또는 확정 최저가를 선언할 수 없다.
- Muse PR #38은 위 잔여 수정 후 데이터 통합 심사 대상으로 전환한다.
- Pickle #34, Muse #38, GPT #37은 총괄 최종 채택과 스키마 합의 전 모두 main 병합 보류.
- canonical main, app loader/UI/APK는 수정하지 않는다.
