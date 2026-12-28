# GPT 정규화 교차표 v1.0 — Pickle·Muse 공통 비교 스키마

- 작성일: 2026-12-28
- 기준 main: `7219734e21d0f8b8f7ac88c0b70a671d478f5066`
- Pickle PR #34 head: `22113b6556406688d805c295704dfc508540ec78`
- Muse PR #38 head: `f3656eb385a271d53b1548a818df867f79cb70dc`
- GPT branch: `chatgpt/four-feature-crossaudit-v1.1-20261228`
- 범위: 공통 시나리오 15건, 비용 항목 165건, 여행 경로 대조 15건
- 적용: 분석·제안 데이터만 생성. 원본 Pickle/Muse namespace, canonical main, 앱 loader/UI/APK는 수정하지 않음.

## 1. 지침·원본 기준

최신 main의 `research/team-directives/2026-12-26-final-research-team-instructions.md`를 읽고 다음 규칙을 반영했다.

- 원본 namespace 및 연구 이력 불변.
- canonical provider / branch를 분리하고 동일 사업자 중복 집계 금지.
- 게시 가격·파생 가격·이월 목록가·추정값을 구분.
- 11개 필수 비용 유형을 동일한 costType으로 매핑.
- 필수 비용이 미확인되면 complete/확정 최저가 순위 금지.
- 실제 결제 가격은 확인 전 `finalPrice=null`.
- 날짜·출발지·도착지·교통수단·출국/귀국 leg가 다르면 같은 route로 join하지 않음.

## 2. 범위와 산출 규모

| 데이터 | 원본 범위 | 이번 정규화 |
|---|---:|---:|
| Pickle 병원/시나리오 | 218곳 / 654건 | 15개 공통 시나리오 추출 |
| Muse 병원/지점/시나리오 | 7개 clinic/branch IDs / 15건 | 15건 전부 매칭 |
| Pickle 비용 갭 | 7,194건 | 공통 15 × 11항목 = 165건 |
| Pickle 여행 판정 | 436건 / 31 corridors | 공통 provider day-trip 대조 |
| Muse 여행 판정 | 15건 | 15건 전부 매칭 |
| 약값 | Pickle 414 / Muse 15 | 15개 scenario-level 숫자 대조 |

정규화된 파일:
- `normalized-overlap-scenarios.json`: 공통 15개 시나리오, 가격·coverage·historical subtotal·legacy quarantine·route join.
- `normalized-cost-component-crosswalk.json`: 공통 11 costType × 15 = 165건과 CKK/Marugoto legacy amount 격리 레코드.
- `normalized-trip-crosswalk.json`: 15개 route candidate pairs. 실제 예약/실행 가능 판정으로 승격하지 않음.

## 3. 공통 약값 대조

- 공통 15개 scenario medicine numeric observations: **15/15 일치**.
- 금액 일치는 가격표 단위·패키지·산술 환산 근거·처방/재고 가능성·실결제를 동일하다고 보장하지 않는다.
- Baba / Lapis의 12펜 환산은 2펜 박스 또는 공식 4펜×3 기반으로 derived.
- MIL A/B는 공식 인바운드 12펜 가격, C는 공식 2펜 박스 가격 조합 파생.
- CKK A/B 공식 12펜, C는 공식 구성가격 파생.
- Marugoto A/B 공식 페이지 가격, C는 `derived_component_sum` (¥36,000 + ¥78,500 = ¥114,500; 공식 단일 혼합 12펜 패키지 아님). Pickle의 backfill provenance는 원본에 남겨둠.
- Slim은 공통 사업자 ID `slim_clinic`, 별도 `slim_nagoya` / `slim_osaka` branch. 약값 공유와 이동경로 공유는 별개.

## 4. 비용 정규화 핵심 결정

### 4.1 비용 항목

`normalized-cost-component-crosswalk.json`은 아래 11개 유형 각각에 대해 Pickle 원본과 Muse 대응 필드를 별도 보존한다.

`medicine`, `consultation`, `clinicMandatoryFee`, `certificate`, `delivery`, `localTransfer`, `internationalTransport`, `koreaLocalTransport`, `japanLocalTransport`, `lodging`, `taxAndPaymentFee`.

- 숫자가 같아도 costType/구간이 다르면 동등 판정을 주지 않는다.
- 비용 값이 없는 것은 0엔이 아닌 null/unknown/unpriced.
- 선택/충돌 증명서 비용은 기본 최저가에 자동 합산하지 않는다.
- 병원→숙소 등 localTransfer와 공항/항만→도심 japanLocalTransport는 별도 구간이다.

### 4.2 CKK·Marugoto의 ¥3,500

두 provider의 A/B/C, 총 6개 시나리오에서 Muse 원본의 `localYen=3500`은 새로운 location/delivery 필드에 따라 다음처럼 격리했다.

- 현재 실제 현지교통비: null / unverified.
- CKK 배송료: 공식 기본 냉장배송 ¥2,000. 원격지역 ¥3,500 규정은 쓰시마 제외로 확인.
- Marugoto 쓰시마 배송/수령: unverified.
- 원본 subtotal에 들어간 ¥3,500: historical legacy amount로만 보존.
- 정규화 cost component에 현재 교통비로 재사용하지 않음.
- 해당 6개 Muse historical totals: `comparableTotal=false`.

원본 15개 총액·산식은 삭제/변경하지 않았다. 분석용 정규화에서만 이력을 격리한다.

### 4.3 총액 정책

| 조건 | normalized 결과 |
|---|---|
| Muse historical total | 기존 원본 값과 formula 일치 유지 |
| Pickle completeness | Pickle scenario summary 상태/누락 항목 보존 |
| 비용 항목이 미확인 또는 경로가 다름 | partial / not comparable |
| 실제 결제 확인 없음 | finalPrice null |
| 완전 총액 | 이번 공통 15건 중 0건 |
| 확정 최저가 순위 | 생성하지 않음 |

이번 산출물은 total을 다시 계산하거나 숫자를 섞지 않는다. 추후 canonical adapter가 source-specific data를 합산하려면 동일 route, same journey, cost inclusion, date, FX convention이 충족되어야 한다.

## 5. 여행 경로 정규화

15개 시나리오별로 Pickle day-trip evidence와 Muse day-trip evidence를 병렬 보존했다.

- Baba/Lapis: 둘 다 Fukuoka 후보지만 Muse는 2026-12-25 carry-forward, Pickle는 2027-03-03 dated listing이고 귀국 시간이 누락됨.
- MIL Osaka: KIX route city는 같지만 Pickle return 18:00, Muse description 18:10 및 별도 selection-screen fare carry-forward. 동일 예약건 아님.
- Slim Osaka: MIL과 같은 route family를 공유하는 듯 보여도 branch-level booking/visit separate. Pickle 18:00과 Muse 18:10 관측 차이 유지.
- Slim Nagoya: Muse Nagoya branch vs Pickle `slim_clinic` chain route가 Osaka/KIX라서 location mismatch. 나고야에 Osaka route를 상속하지 않음.
- CKK/Marugoto: 도쿄 온라인 provider와 쓰시마 배송·수령 후보를 분리. Pickle 도쿄 비행 후보와 Muse 부산-쓰시마 선박 후보는 route join 대상 아님.

Muse 15개 여행 레코드 모두 `returnTimeConfirmed=false`, `actuallyBookable=unverified`. 따라서 normalized verdict를 feasible로 승격하지 않았다. Pickle의 2개 feasible은 해당 가정하 산술 가능/dated listing 조합이며 실제 bookability는 unverified.

## 6. 정규화 판정

- 약값: 공통 15/15 숫자 일치. 일부는 공식 12펜 패키지가 아닌 환산·구성 합산.
- 비용: 165개 crosswalk 생성. 각 팀의 원본 상태·수치·근거를 그대로 나란히 보존.
- 여행: 동일한 실제 예약 route pair는 0건으로 취급. route candidate는 별도 유지.
- 총액: 완전 비교가능 총액 0건. 확정 순위 0건.
- 원본 데이터 수정: 0건.
- main/app/loader/APK 수정: 0건.

## 7. 다음 통합 승인 게이트

1. 프로젝트 총괄이 공통 schema and adoption rules 승인.
2. CKK/Marugoto delivery/pickup destination과 local transport를 실제 증거로 확인.
3. route join에 필요한 exact date, outbound/return flight/ferry legs, fare scope, baggage/fees 확인.
4. clinic-mandatory-fee / certificate / extra clinic local transfer 등 null 항목 검증.
5. 이후에만 canonical adoption list, app mapping and tests 제안.
6. 별도 총괄 승인 전 PR #34/#38/#37 모두 main 병합 보류.

