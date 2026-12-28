# GPT 독립 교차검증 — Pickle 4대 기능 v1.0

- 검토 시각: 2026-12-28 09:08:20 KST
- 대상 PR: #34
- 기준 main: `8f9a7d5fb5ac454e62a262e70796aa43a6c0baf0`
- Pickle head: `9f722380d81483550ea7fe2597e67e18f2a26594`
- 검토 범위: 구조·카운트, 4개 기능의 판정 규칙, 공식 병원 페이지 표본 재확인, 내부 수치 불일치 및 Muse 결과와의 동일조건 대조
- 역할: 독립 검증. Pickle 결과의 최종 채택, main 병합, 앱 schema/loader 변경은 총괄 승인 범위.

## 1. PR 및 구조 검토

PR #34는 최신 main을 base로 하며 17개 파일을 `research/4features-v1/pickle/` 아래에만 추가했다. `data/`, `data/manifest.json`, 기존 앱·APK는 수정하지 않았다.

| 기능 | 기록 규모 | 검토 결과 |
|---|---:|---|
| AI 조사 결과 대조 | 218 × 24 = 5,232 | Pickle 단독 관찰. single_source 1,144 / unverified 3,607 / not_checked 480 / conflicting 1 / consistent 0 |
| 총비용 미확인 | 7,194 item / 654 scenario summary | unpriced 453 / partial 201 / complete 0 |
| 실행 가능성 | 31 corridor / 436 clinic scenarios | pending 314 / conditional 98 / infeasible 22 / feasible 2 |
| 공개가·실결제가 검증 | 414 | finalPrice 414건 모두 null, 결제 확인 0 |

5,232건은 3개 조사팀이 대조를 완료한 건수가 아니다. 현재 제출은 Pickle 단독 관찰이므로 `consistent=0`은 정상이다. Muse/GPT 관찰값이 동일 병원·동일 용량·동일 펜수·동일 기간·동일 확인 기준으로 연결된 뒤 대조해야 한다.

## 2. 공식 페이지 독립 재확인 결과

### 2.1 MIL CLINIC OSAKA — 실행 불가 판정 재검토

Pickle의 `trip-feasibility.json`은 `mill_clinic_osaka`를 당일치기·1박 모두 `infeasible`로 표시하고 blocker를 비거주자 처방 불가/운영 정보 unavailable로 둔다. 그러나 Pickle 자신의 `cross-check-records`에는 해당 병원의 `visitor.foreignPatientAccepted=true`, `visitor.nonResidentPrescription=eligible`가 기록돼 있다.

더구나 현행 MIL 공식 페이지는 외국 국적 방문객에 대한 Inbound Visitor Pricing, 여권 기반 본인확인 후 처방 가능을 안내한다. 따라서 현재 `infeasible`는 Pickle 내부 관찰 및 공식 페이지와 상충한다.

**권고:** `infeasible`를 철회하고 `conditional` 또는 `pending`으로 재검토한다. 방문객 자격과 실행 가능성은 분리한다. 재고·의사 처방량·예약·당일 수령은 별도 확인 대상이다.

공식 가격 대조: 12펜 7.5mg ¥88,000, 10mg ¥118,000, 12.5mg ¥157,000. C 혼합(10mg 4펜 + 12.5mg 8펜) ¥146,000은 공식 혼합 패키지라고 단정하지 말고 2펜 단품가 조합의 파생 산식으로 표시한다.

### 2.2 슬림클리닉 처방증명서 — 필수 여부

현재 공식 한국어 FAQ는 처방받는 모든 분에게 처방증명서를 필수 발급한다고 명시하고, ¥3,300은 약값과 별도인 발급비라고 설명한다. 따라서 2026-12-16 현장 경험에서 '별도 결제'했다는 사실만으로 선택 발급이라고 결론 내릴 수 없다. 별도 결제는 필수 발급과도 양립한다.

**권고:** 직접적인 공식 예외 또는 최신 공식 변경이 확인되지 않는 한 `mandatory=true`, ¥3,300으로 취급한다. `conflicting`은 '별도 결제'만을 근거로 유지하지 않는다. 기본 비교 총액에서 제외하면 안 되며, 약값과 별도 필수비로 합산한다.

### 2.3 Lapis Clinic Tenjin — 증명서 선택 비용

현행 공식 가격 개정 페이지는 의료증명서 발급을 원하는 경우 ¥3,000이라고 명시한다. 따라서 Lapis 증명서는 optional로 분류하고 기본 최저가에는 넣지 않으며, 요청 시 추가 비용으로 표시한다. 해외 거주자 초진료 ¥4,000, 7.5mg 4펜 ¥27,000, 10mg 4펜 ¥33,000도 확인했다.

Pickle A ¥81,000 / B ¥99,000(4펜×3 파생)과 Muse의 약값 기록은 동일하다. Muse가 증명서 비용을 미확인/optional_unconfirmed로 둔 부분은 이번 공식 페이지 확인으로 해결 가능하다.

### 2.4 Beans Clinic Ikebukuro — 신규 후보

공식 해외 방문객 페이지는 7.5mg 4펜 ¥38,000(세금 및 진찰료 포함), 진찰료 없음, 의약품 휴대증명서 ¥10,000/부를 안내한다. 12펜 ¥114,000은 4펜가×3의 파생 금액이며 공식 12펜 패키지가 아니다. 실제 처방 수량은 귀국국가의 반입 제한과 건강상태·용량 증량 등을 보고 의사가 결정한다.

**권고:** 신규 후보로 보존하되, 12펜 처방 보장이나 확정 총액으로 표시하지 않는다. ¥10,000 증명서는 발급 서비스 가격으로 별도 표기하고, 기본 총액에 필수로 넣으려면 발급 필요 조건을 별도로 확인한다. 도쿄 왕복 교통·현지 이동·숙박 등 비용을 조사하기 전에는 다른 도시의 총액 최저가와 직접 순위 비교하지 않는다.

## 3. 실행 가능성 데이터의 수정 필요 사항

### 3.1 오사카 슬림클리닉 당일치기

2027-03-03 ICN 07:30 → KIX 09:15, KIX 출발 귀국 18:00의 검색목록 시각과 공식 진료 안내를 결합하면 시간 계산상 방문 후보가 될 수 있다. 공식 FAQ는 10:00~18:00 예약, 30분 단위, 접수부터 처방까지 30~60분, 처방 확정 후 당일 수령을 안내한다.

그러나 Pickle 자료는 `actuallyBookable=unverified`이고 2027년 2월 예약 날짜는 아직 열리지 않았다고 기록한다. 따라서 앱에는 **시간 계산상 가능 / 예약·좌석 미확인**으로 표시하고, 실제 날짜·시간 슬롯이 열려 예약 가능한 경우에만 확정 가능으로 승격한다.

### 3.2 오사카 슬림클리닉 1박

1박 시나리오의 귀국편 `departureTime`, `arrivalTime`, `travelDuration`이 모두 null인데 `verdict=feasible`로 저장돼 있다. 귀국편 시각 없이 귀국 버퍼를 검증할 수 없으므로 이 판정은 내부 논리와 맞지 않는다.

**권고:** `pending`으로 변경하고 귀국편 시각·운항일·현지 공항 이동 시간을 채운다.

### 3.3 근거 URL 분리

일부 `clinicScenarios`의 `sourceUrl`은 항공사 페이지인데 blocker는 병원 외국인 처방 자격이나 폐원 상태를 설명한다. 항공편 출처를 병원 자격 근거처럼 읽지 않도록 필드를 분리한다.

권장: `transportEvidenceUrl` / `clinicEligibilitySourceUrl` / `clinicBusinessHoursSourceUrl` / `appointmentSlotEvidenceUrl`.

## 4. 비용 데이터 내부 불일치

Pickle의 `unverified-and-conflicts.md`에 다음 데이터 무결성 이슈가 스스로 기록돼 있다.

- 기존 `costBreakdown` 약값과 `candidateTotals` 약값 불일치 4건: Kyoto Ginza Biyo C, Niigata Shimura Skin A/B, Online MegaCli A.
- `costBreakdown.lodging`과 `costTotals.lodgingYen` 불일치 23곳.

이 불일치가 계산 파이프라인에서 어느 필드가 source-of-truth인지 결정되기 전에는 해당 병원 총액을 합산·정렬하면 안 된다. 차이를 숨기거나 임의로 한쪽 값을 덮어쓰지 말고, 원본 보존 + 산식 + 기준 필드 + 확인 시각을 함께 기록해야 한다.

## 5. 아직 상충으로 유지할 항목

- Baba Total Care 10mg 이상: 일본어 페이지의 재고 부족·LINE 사전상담과 한국어 해외거주자 페이지의 예약 선택 안내가 다르다.
- Ecru Clinic 채혈비: 영문·한국어 ¥3,300, 일본어 ¥5,500.
- PanStar Miracle 정기 도크 종료일: 영문 공지 2027-03-02 종료·3/3 재개, 일본어 공지 3/3까지로 읽힐 수 있는 표기.
- Kanagawa Tifa 2.5mg 가격, DMM 배송비, CKK 전화 문의 등 Pickle conflict log의 나머지 항목.

## 6. 세 팀 데이터 연결 전 필수 정규화

Pickle의 가격 키는 `price.7.5mg.12pens`, `fee.consultation` 등이고 Muse의 비교값은 `drugYen`, `totalKrwExclCert`, `certificateYen` 등으로 다르다. 이 상태에서 단순 recordId나 clinicId만으로 합치면 약값·진찰료·전체 총액을 같은 필드로 오인할 위험이 있다.

대조키는 최소 `clinicId + branch/city + fieldName + dose + pens + durationMonths + priceBasis + checkedAt`을 사용한다. 팀별 원본 관찰은 별도 보존하고, 정규화된 파생 비교값은 새 레코드로 만든다. 서로 다른 시간대의 환율은 같은 원화 총액으로 바로 비교하지 않고 JPY 소계부터 비교한다.

## 7. 완료·미완료

완료:
- PR #34 범위 및 namespace 격리 확인
- 4대 기능 자료구조·규모 확인
- MIL 공식 방문객 처방정책 재확인
- Slim 공식 증명서 의무 발급·예약 FAQ 재확인
- Lapis 공식 증명서 선택 비용 재확인
- Beans 신규 공식 페이지 재확인
- 내부 비용 불일치 및 실행판정 오류 신호 기록

미완료:
- MIL 실제 날짜 예약·재고·의사 처방량 확인
- 오사카 슬림클리닉의 2027-03-03 예약창 오픈 후 실제 슬롯 확인
- 슬림클리닉 1박 귀국편 시간 확정
- 4개 약값·23개 숙박비 불일치 원본 추적
- 3개 팀의 공통키 매핑 및 동일조건 대조 실행
- Ecru·PanStar·Baba 정책 충돌 직접 해결

본 문서는 GPT 독립 감사 결과이며 Pickle 데이터를 수정하거나 최종 채택하지 않는다. main 병합, 앱 schema/loader 변경 및 APK 반영은 수행하지 않았다.