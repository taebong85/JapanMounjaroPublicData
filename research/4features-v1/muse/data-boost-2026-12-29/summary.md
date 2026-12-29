# 4대 기능 데이터 보강 v1.2 최종 보완 보고

- 확인 시각: 2026-12-29T21:18:29+09:00
- 기존 corridor 31건 감사: 귀국시각 누락 25건 = 공식 재조회 가능 16 / 운휴·종료 2 / historical 미확인 7. 이번 보완으로 실제 채운 귀국시각은 0건(공식 날짜별 예약화면 미확인).
- 신규 18건: 날짜 확정 왕복 0건, 시간표 후보 18건(항공 12·선박 6). 전부 verdict=pending, actuallyBookable=unverified, arithmeticFeasible=null.
- clinic-scenario 연결: 0건. 기존 18건은 route-candidates.json으로 재분류, 원본 rawEvidence 보존.
- F4 20건: advertisedPrice 숫자 7건(선박 4·숙박 APA 3), 나머지 null. checkoutPrice 확인 0건, finalPrice/actualExpense 전부 null, rankingEligible=false.
- 운휴: 씨플라워 2027-03-03 이용 불가, 03-02 conflicting. 팬스타 미라클 한국 공식 03-03 재개 예정 vs 일본 공식 점검 03-03까지로 conflicting. 뉴카멜리아 02-20 부산발·02-21 하카타발 없음. 퀸비틀 종료 확정.
- 항공 정정: 7C1301 도착 08:50, 7C1101 도착 10:35, 7C1102 출발 11:35, KE2134 도착 21:35. 7C1302·KE703/704 도착시각은 충돌로 null.
- 숙박: APA 3곳 공식 냉장고·통상요금 확인, 도요코인 3곳은 호텔 제공 리스팅 근거 유지. medicineStorageSuitability 전부 unknown.
- 미확인 이유: 항공사·선사·숙박 날짜별 예약화면의 좌석/공실/최종가를 공개 텍스트 조회로 확인하지 못함. 로그인·예약·결제 없음.

## v1.2 잔여 2건 (2026-12-29T21:24:49+09:00)
- corridors.json 중복 제거: corridor_audit 31건만 유지, route_candidate 0건. 신규 18건은 route-candidates.json에만 보존(ID·내용 무변경), 중복 ID 0, clinic-scenarios 0건, 날짜 확정 왕복 0건.
- F4 선박 출처 분리: ferry-01 가격=hotdealscan(2차)/운항=DAEA 공식, ferry-02 가격=badahana(2차)/운항=DAEA 공식, ferry-03·04 가격=2차 출처/공식 운항 출처 null. 공식 가격표 직접 확인 아님, checkout/final/actual null, rankingEligible=false 유지.
