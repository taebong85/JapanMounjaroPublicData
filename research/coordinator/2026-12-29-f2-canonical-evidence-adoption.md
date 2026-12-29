# 총괄 F2 공식 근거 canonical 반영 — 2026-12-29

## 범위
- 기준 main: `090c526fc7605275a9e7beb9548232de67209cd9`
- 근거: Pickle PR #57 v1.1, 기존 `4F2|clinic__scenario|costType` ID로 canonical 7,449건과 대조
- 반영 대상: **77개 기존 비용 구성요소** (약값 26, 진찰료 51)
- 변경된 part: part-01 (19건), part-02 (35건), part-03 (15건), part-04 (8건)
- 신규 record 생성 0건. 기존 ID와 recordCount 유지.
- HTTPS 공식 출처·checkedAt·evidenceBasis를 반영하고, 검증된 0엔은 `explicitZero=true`.

## 반영 기준
`resolution=resolved`, `status=verified`, HTTPS sourceUrl, checkedAt 존재, canonical ID exact match, 기존 status가 verified가 아닌 행만 갱신. 이미 verified인 20건은 덮어쓰지 않았다.

## 예외 및 제외
- Koyomi A/B/C 5개 대상 행 제외: 해외 단기 방문객 최대 1개월·4펜 제한으로 12펜·3개월 방문객 시나리오는 ineligible.
- DMM consultation 3건 제외: 신규 신청 단회 4펜만 접수; 12펜 구매 가능성·비거주 방문객 적격성 unconfirmed. DMM 약값 A/B는 derived_4pen_x3이고 C는 null.
- Geunal consultation 3건 제외: 무료 초진 공지가 Mounjaro에 적용되는지 확인되지 않음.
- Kajiyama consultation 3건 제외: 일반 진찰료와 Mounjaro 처방 시 무료 조건·온라인 배송료 범위가 충돌.
- Okinawa Skincare consultation A/B/C는 외국인 초진 기준 **¥2,200**으로 반영. 같은 공식 페이지의 ¥1,100은 국내 일반 초진 또는 외국인 재진 요금이므로 적용하지 않았다.
- F1 신규 관찰 239건은 raw research namespace에만 유지. 비교키 중복 70건 중 30건 값이 달라, 앱 비교기가 최신 관찰 우선 규칙을 갖추기 전에는 canonical comparison에 합치지 않는다.
- Muse route candidates 18건은 날짜 확정 왕복 0건이므로 route/feasibility canonical에 반영하지 않는다.
- F4 20건은 checkout/final/actual 미확인이므로 가격 순위·실제비용에 반영하지 않는다.

## 검증
- canonical cost-component recordCount 7,449 유지.
- evidenceCounts 재계산: `verified=1019`, `verifiedZero=48`, `explicitZeroMarked=159`, `unknown=6430`, `conflicting=0`.
- 기존 verified 레코드 덮어쓰기 0건.
- 앱 `assessCostScenario` 규칙으로 678개 병원·시나리오·조사팀 그룹을 재평가: 반영 전 complete 0, 반영 후 complete 0. 678개 그룹 모두 partial.
- root `completedTotalCostClinics=0`, `completedComparableTotals=0` 유지.
- checkout/final/actualExpense, F3 actualBookability, personal expense, App/UI/loader/APK 변경 없음.
