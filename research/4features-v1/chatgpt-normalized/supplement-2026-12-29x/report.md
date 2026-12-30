# GPT 독립 조사팀 4대 기능 v1.2 — 2026-12-29 보완

## 실행 범위와 기준
- checkedAt: 2026-12-29T23:58:24+09:00
- PublicData main: `48ecd33dda19779dbba22df61922fe5447ae11b1`
- 이번 회차는 기존 결과를 복사하지 않고 새 공식 안전성 공지를 직접 확인한 제한 보완이다.
- 조사 범위 전체(병원별 가격·외국인 자격·재고·예약·항공/선박 결제단계)를 완료했다고 주장하지 않는다.

## 신규 공식 관찰
PMDA는 2026-12-23자 문서에서 tirzepatide를 포함한 GIP/GLP-1 작용제의 사용상 주의를 개정한다고 명시했다. 중요 기본 주의에 급성 신장장애, 영양장애, 케토아시도시스, Mallory-Weiss 증후군 및 NAION 관련 주의를 추가하고, 중대한 부작용 항목에 중증 식욕감퇴·설사·구토를 추가한다. PMDA는 NAION과 약물의 인과관계가 현재 명확하지 않다고 별도로 적었다.
- 공식 원문: https://www.pmda.go.jp/files/000284084.pdf
- MHLW 연도별 개정 목록: https://www.mhlw.go.jp/stf/newpage_72757.html

이 업데이트는 병원 처방 가능 여부, 외국인 적격성, 처방 펜 수, 가격 또는 재고를 입증하지 않는다. 앱 데이터에 반영할 경우 의료진 안내/안전 공지의 출처 이력으로만 다루고, 가격·여행 가능성에 직접 연결하지 말아야 한다.

## F1~F4 판정
- F1: 신규 1건, `single_source` 1. 동일 비교키의 Pickle/Muse 관찰을 확인하지 못했으므로 consistent/conflicting으로 처리하지 않았다.
- F2: A/B/C 3개 시나리오 모두 이번 회차 신규 비용 확인 없음. 모두 `partial`; complete 0.
- F3: A/B/C 3개 시나리오 모두 왕복편·진료 슬롯·방문객 처방·재고·냉장 수령의 전 연결 확인 없음. 모두 `pending`; feasible 0.
- F4: 신규 가격단계 관찰 0건. checkout/final/actualExpense 증거 없음; finalPrice와 actualExpense는 null 원칙 유지.

## 한계 및 다음 검증
1. 각 클리닉의 지점별 공식 가격·처방정책·방문객 자격·재고를 새로 직접 검증하지 못했다.
2. 2027-02-15~03-03의 날짜별 왕복 항공·선박 예약 화면과 결제 직전 가격을 검증하지 못했다.
3. 서울 자택↔공항/항만, 일본 현지 병원/수령지 이동, 숙박 및 냉장 배송을 동일 조건으로 연결하지 못했다.
4. 따라서 complete 후보, 확정 최저가, feasible 원정은 이번 회차에서 제시하지 않는다.

## 보존·안전
- GPT 전용 `research/4features-v1/chatgpt-normalized/` 경로에만 신규 산출물을 제출한다.
- Pickle/Muse namespace, canonical data, PublicData main, 앱 코드/UI/loader/APK를 수정하지 않는다.
- 개인정보·예약번호·영수증·실결제 증거·토큰·API 키를 포함하지 않는다.
- 총괄의 최종 채택·통합·main 병합·앱 반영 판단을 요청한다.
