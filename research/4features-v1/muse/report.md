# Muse 4대 기능 v1.1 복원·최신화 보고서

- 기준 main: 7219734e21d0f8b8f7ac88c0b70a671d478f5066 (작업 전 원격 확인 동일)
- 생성: 2026-12-28T12:18:58+09:00
- 원칙: 기존 Muse 결과 보존, Pickle/GPT 복사 없음, main 직접 병합 없음, finalPrice=null 유지

## 보존·보완 현황
1. 기존 Muse 결과 보존: 15개 시나리오 (2026-12-28 09:30 정기조사 레코드), 직전 08:08 15개는 previousValue/이력으로 연결
2. 신규 보완: 전용 폴더 구조화, 비교 키 부여, 산식 재계산 검증, 환율 유형 명시
3. 수정: 가격·조건 수정 0건 (재조사 아님)
4. 변경하지 않은 건수: 15개 총액 전부
5. 병원 조사 범위: 7곳 구조화 (baba_totalcare, ckk_online, lpc_tenjin, marugoto_beauty, mill_clinic_osaka, slim_nagoya, slim_osaka). 218곳 전수는 아님 — 실제 커버리지 명시
6. 가격 자료 범위: A/B/C 15개 시나리오
7. 총비용 시나리오: 15개, 전부 partial, complete 0건
8. 교통 구간·일정: 15개, verdict 분포 {'pending': 1, 'conditional': 12, 'infeasible': 2}
9. 공식 출처: 병원별 sourceUrl + sources.json
10. 미확인·충돌: unverified-and-conflicts.md 참조
11. 실제 결제 확인: 없음, finalPrice=null, bookingStage=listing_observed
12. 기존 15개 산식: round(yenSubtotal×rate)+fare+koreaLocal 재계산 15/15 일치 (환율 8.2445, 08:08의 8.2708 산식은 이력 보존)
13. 미해결: 귀국편 시각, 최종결제가, 숙박 여행일 가격, CKK/마루고토 비거주·수령, Slim 증명서 충돌
14. 앱 반영 주의: partial 총액을 확정 최저가로 표시 금지, market quote 환율을 ECOS 공식 환율과 혼용 금지

## 기능별
- ① 대조: cross-check-records.json 45건 (15×3필드)
- ② 미확인 비용: cost-gaps.json 165건 (15×11항목)
- ③ 실행 판정: trip-feasibility.json 15건, feasible 0건 (귀국 시각 미확인)
- ④ 가격 검증: price-verification.json 15건, finalPrice 전부 null
