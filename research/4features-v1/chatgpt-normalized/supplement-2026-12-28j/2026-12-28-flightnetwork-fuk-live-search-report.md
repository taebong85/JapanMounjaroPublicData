# GPT 추가 검증 — Flight Network 실시간 FUK 왕복 조합

- 확인 시각: 2026-12-28T13:18:00+09:00
- 대상: ICN↔FUK, 2027-03-03, 성인 1명, 이코노미, 직항 왕복.
- 검색 공급자: Flight Network. 한국 시장(KR) 결과가 반환되지 않아 미국 시장(US) 결과가 제공됨.

## 1. 동일 항공사 왕복 조합 1건

| 구간 | 편명 | 시각 |
|---|---|---|
| ICN→FUK | Jeju Air 7C1401 | 06:30–07:55 |
| FUK→ICN | Jeju Air 7C1404 | 13:00–14:30 |

- Flight Network 표시 총액: USD 214.03 (US market).
- 위탁수하물: 15kg 포함 표시.
- 기내수하물: 1개, 최대 8kg; 개인 소지품 1개.
- 직항, selfTransfer=false.
- 이 조합의 귀국 시각은 앞서 발견한 Jeju 7C1404 13:00–14:30 schedule candidate와 일치한다.

**중요:** KR market search가 비어 US market으로 조회된 가격이다. USD 214.03을 환율 환산해 한국 가격처럼 사용하거나 Pickle의 Trip.com ₩293,500을 교체하면 안 된다. 같은 출국편 시간이더라도 판매시장·운임상품·수하물·발권조건이 다를 수 있다. 최종 결제와 좌석은 여전히 확인되지 않았다.

## 2. 다른 조합

검색에서는 Jin Air→Jeju Air, Jin Air→Eastar, Jeju→Eastar 등 selfTransfer=true 조합도 반환됐다. 별도 발권/셀프 환승 위험이 있으므로 기본 비교에서는 제외하고 대안 관찰로만 보존한다.

## 3. Pickle와의 대조

Pickle는 ICN→FUK Jeju 7C1401 06:30–07:55, ₩293,500 왕복 목록가를 관찰했지만 귀국편 번호/시각은 저장하지 않았다. Flight Network의 Jeju 7C1401+7C1404 조합은 귀국편 후보를 설명해 주지만, Pickle listing이 동일한 7C1404를 선택했는지, 동일한 운임 family인지, 한국시장 가격이 얼마인지 입증하지 않는다.

따라서 exact fare-to-return join=false, finalPrice=null, actuallyBookable=unverified 유지. 당일치기 판정도 pending/conditional 상태에서 승격하지 않는다.

## 4. 제출 및 잔여 확인

- 이 기록은 GPT namespace에만 append. Pickle/Muse 원본, main, 앱 파일 변경 없음.
- 한국시장(KR) 실시간 검색 또는 Trip.com의 동일 항공편·동일 운임 등급·동일 수하물 조건의 최종 체크아웃이 필요.
- 항공편 좌석·운항 확인과 병원 진료/재고/도착 후 이동시간까지 확인되기 전 완전 총액/최저가 순위 금지.