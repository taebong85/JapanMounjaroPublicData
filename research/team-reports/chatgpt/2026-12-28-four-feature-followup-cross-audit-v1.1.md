# GPT 독립 교차검증 후속 v1.1 — Pickle PR #34 보완 반영 및 최신 main 재기준화

- 확인 기준 시각: 2026-12-28 12:12 KST (+09:00)
- 저장소: `taebong85/JapanMounjaroPublicData`
- 기준 main: `7219734e21d0f8b8f7ac88c0b70a671d478f5066`
- Pickle PR #34 head: `22113b6556406688d805c295704dfc508540ec78`
- 이전 GPT PR #35 head: `7b46154e82681a436a7bc6a3849cf28dc936e874`
- 새 GPT 감사 브랜치: `chatgpt/four-feature-crossaudit-v1.1-20261228`
- 실행 유형: 즉시 1회 후속 감사
- 역할: 독립 검증 및 evidence-based recommendation. 최종 채택·main 병합·앱 반영은 총괄 승인 전 수행하지 않음.

## 1. 최신 공통 지침 준수
2026-12-26 최종 공통 지침 원문을 최신 main에서 재확인했다.
- Pickle/Muse/GPT 독립 namespace 보존.
- 추정·환산·2차 출처를 공식가·실결제액·확정 최저가와 구분.
- 외국인 진료, 비거주자 처방, 의사 판단, 재고, 예약, 수령 방식을 별도 상태로 유지.
- 필수 비용 미확인 시 complete 및 확정 최저가 순위 금지.
- 기존 이력 삭제·덮어쓰기 금지.
- main 직접 변경 및 앱 반영 금지.

## 2. Pickle PR #34 v1.1 — 독립 재검증

GitHub 실제 PR 상태:
- OPEN, MERGEABLE.
- base main = `7219734e21d0f8b8f7ac88c0b70a671d478f5066`.
- head = `22113b6556406688d805c295704dfc508540ec78`.
- branch는 main 대비 ahead 4 / behind 0.
- PR 자체는 미병합. 기존 main 동기화 merge commit `c33d2ea7d73eafc533f86d9ff1fa4b7b4890a3e5`은 PR 병합과 다르다.

독립 확인:
1. `trip-feasibility.json`: 436 scenarios, 31 corridors. verdict 집계 pending 316 / conditional 98 / infeasible 20 / feasible 2. 귀국 시각이 누락된 feasible 0건. MIL·Slim Osaka 1박은 pending, arithmeticFeasible=null, actuallyBookable=unverified로 정정됨.
2. Shimura: 한국 방문객 안내 및 예약 폼을 근거로 visitorPolicy eligible_verified, nonResidentPrescription eligible로 기록하되 prescriptionStatus=doctor_decides, 12펜 보장 unconfirmed, stock unverified, actual booking unverified를 보존. pickup clinic_pickup와 hotelDelivery unverified를 구분.
3. MIL: clinic_pickup 경로의 배송비 0엔 레코드에 pickupPathId=clinic_pickup가 붙고 hotel_delivery 대안의 6박스 이하 ¥2,200 / 7박스 이상 ¥3,300 및 원격지 +¥1,500 conflicting이 별도 관리됨. 병원 왕복 이동비와 호텔 배송비 중복 합산 금지 규칙 확인.
4. 미해결 5개 항목은 새 근거가 없어 conflicting/unverified 상태 유지.
5. complete clinics 0, lowestCostRanking=null, finalPrice null 유지.

판정: **Pickle v1.1 후속 수정은 내용상 PASS.** 단, PR 병합 전 세 팀 통합 판단과 총괄 승인이 필요하다.

## 3. 기존 GPT PR #35의 기준 문제와 조치
이전 PR #35는 base main `8f9a7d5...`에 고정돼 최신 main `7219734...`보다 뒤처져 있었고 GitHub mergeable=false였다.
따라서 기존 브랜치를 main 위에서 단순 추가 커밋하지 않고, 최신 main에서 새 GPT 감사 브랜치를 만들고 기존 GPT 전용 산출물을 보존하는 방식으로 재기준화했다.
- 기존 GPT archive part-01~10 보존.
- 기존 GPT의 Muse 감사 보고서, Pickle 감사 보고서, 총괄 판단 제안서 보존.
- 최신 main의 Muse history, Pickle history, manifest 및 모든 기존 파일은 main 기준으로 유지.
- `data/manifest.json`은 최신 main의 파일 목록을 기준으로 기존 GPT archive 10개를 추가 등록하고, 이전 GPT 감사 메타데이터를 보존.
- 기존 PR #35는 기록·비교용으로 남기며, 새 브랜치의 PR에서 최신 main 기준 검증을 진행한다.

## 4. Muse 결과 — 현재 확인 범위와 한계
최신 main에는 Muse 정기 이력 업데이트가 반영되어 있다. 그러나 이번 후속 확인에서 main의 Muse history만으로 4대 기능 v1.1의 최신 독립 원본 제출물 전체를 확인할 수 없었다.
따라서 이전 GPT Muse 감사(v1.0)의 15개 총액 산식 검증 결과를 현재 v1.1 데이터에 그대로 승계하지 않는다.
최신 main에서 확인한 별도 Muse v1.1.3 통역 자료는 총 55건, verified_official 13 / pending 42, constructed_example 18건 pending 유지다. 이 자료는 4대 기능의 병원·교통·총비용 데이터와 다른 작업 범위이므로 기능 4대 조사 결과의 대체 자료로 취급하지 않는다.
결론: Muse 최신 4대 기능 원본/manifest가 총괄 비교 기준에 제공되기 전까지 세 팀의 최종 채택 판정은 보류한다. Muse 데이터를 추정하거나 Pickle 결과로 대체하지 않는다.

## 5. 세 팀 공통 비교를 위한 총괄 기준
| 영역 | Pickle v1.1 후속 | GPT 독립 감사 | Muse 최신 4대 기능 |
|---|---|---|---|
| 일정 feasibility | 436 시나리오 재검증, 누락 귀국시각 feasible 0 | 동일 규칙으로 추가 비교 | 최신 원본 확보 필요 |
| 방문객 처방 | Shimura 정책 정렬, 의사 판단·12펜 보장 분리 | 공식 근거와 상태 구분 확인 | 최신 원본 확보 필요 |
| 수령 경로 | MIL clinic_pickup / hotel_delivery 분리 | 비용 중복 방지 확인 | 최신 원본 확보 필요 |
| 가격/총액 | complete 0, ranking null | 미확인 필수항목을 complete로 승격 금지 | 최신 원본 확보 필요 |
| 미해결 충돌 | 5개 상태 보존 | 충돌은 해소 근거 없으면 보존 | 최신 원본 확보 필요 |

## 6. 총괄 권고 — 승인 전
1. Pickle PR #34는 수정 내용 PASS로 기록하되 main 병합은 세 팀 비교가 끝날 때까지 보류.
2. GPT 감사 자료는 최신 main 기준 별도 브랜치/PR로 제출하고, Pickle·Muse namespace는 수정하지 않는다.
3. Muse 4대 기능 최신 원본이 제출되면 동일 clinicId + scenarioId + costType + dose/pens + checkedAt 범위로 비교한다.
4. 충돌은 source URL, 관찰일, 적용 범위, 가격 단위, 배송·진료 경로별로 나눠 원인을 기록한다.
5. 총비용 complete 및 최저가 순위는 모든 필수항목이 동일 조건으로 확인된 경우에만 승인한다.
6. 앱 loader/schema 변경, canonical main 반영, APK 빌드·배포는 별도 총괄 승인 전 수행하지 않는다.

## 7. 무결성 및 보존 범위
- 최신 main의 전체 트리를 기반으로 GPT 전용 archive 및 보고서만 추가.
- 기존 GPT archive part-01~10 blob을 그대로 재사용해 내용 보존.
- Pickle/Muse namespace와 canonical data를 수정하지 않음.
- 새 manifest의 files 목록은 최신 main 기준 + 기존 GPT archive 10개.
- PR 자체의 최종 병합은 수행하지 않음.
