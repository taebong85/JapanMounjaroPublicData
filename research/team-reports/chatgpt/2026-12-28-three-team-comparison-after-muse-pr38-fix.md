# GPT 총괄 독립 교차대조 후속 보고서 — Muse PR #38 수정 완료 및 3팀 비교

- 작성 기준일: 2026-12-28 (KST)
- 저장소: `taebong85/JapanMounjaroPublicData`
- 기준 main: `7219734e21d0f8b8f7ac88c0b70a671d478f5066`
- Pickle PR #34 head: `22113b6556406688d805c295704dfc508540ec78`
- Muse PR #38 head: `f3656eb385a271d53b1548a818df867f79cb70dc`
- GPT PR #37 branch: `chatgpt/four-feature-crossaudit-v1.1-20261228`
- 작업 성격: Muse 후속 감사, Pickle/Muse 공통 자료 비교, canonical adoption recommendation
- 권한 경계: main 병합·canonical data 변경·앱 loader/UI/APK 변경 없음

## 1. GitHub 상태 재확인

| PR | Head | 상태 | Base | 판단 |
|---|---|---|---|---|
| Pickle #34 | `22113b6556406688d805c295704dfc508540ec78` | OPEN / MERGEABLE / 미병합 | main `7219734e...` | 내용상 기존 후속 수정 PASS, 통합 채택 보류 |
| Muse #38 | `f3656eb385a271d53b1548a818df867f79cb70dc` | OPEN / MERGEABLE / 미병합 | main `7219734e...` | 지정한 5개 국소 수정 반영 |
| GPT #37 | `f4a3c72e194c8a24edac91b3b593aede4714ccef` (이 보고서 추가 전) | OPEN / MERGEABLE / 미병합 | main `7219734e...` | 본 보고서를 같은 GPT branch에 추가 |

Muse PR #38은 base 대비 2 commits ahead / 0 behind이며, latest head는 사용자가 전달한 commit과 일치한다. PR 변경 파일 10개이며 main에는 병합되지 않았다.

## 2. Muse PR #38 — 5개 수정 확인

| 지적사항 | latest JSON에서 확인한 결과 | 판정 |
|---|---|---|
| Slim Nagoya B/C verdict | `pending`, `returnTimeConfirmed=false`, `arithmeticFeasible=null`, `actuallyBookable=unverified` | 반영 |
| CKK·Marugoto 위치/수령 분리 | Tokyo provider location, Tsushima delivery destination 별도. 현지교통비 null/unverified | 반영 |
| Slim 공통 사업자 ID | `canonicalProviderId=slim_clinic`, branchId 나고야/오사카 분리 | 반영 |
| Marugoto C 가격 유형 | ¥114,500 = ¥36,000 + ¥78,500, `derived_component_sum`, `officialPackage=false` | 반영 |
| manifest 개수 | `fileCount=9`, `totalFileCount=10`, `files.length=9` | 반영 |

독립 파싱 결과:
- Muse scenario summaries 15건.
- 총액 산식 재계산 15/15 일치.
- trip-feasibility 15건: pending 3 / conditional 12.
- price-verification 15건, finalPrice non-null 0건.
- costStatus 15건 모두 partial.
- manifest payload 등록 9개, totalFileCount 10개, totalBytes 343,911B. manifest에 기록된 개별 파일 bytes 합계도 343,911B와 일치.
- Muse 보고서에는 해시 재검증 PASS로 기재되어 있다. 이 후속 감사 도구 세션에서는 SHA-256을 독립 재실행하지 못했으므로 해시 PASS는 Muse 자체 검증 보고 결과로만 기록한다.

### 잔여 총액 주의사항 — 반드시 유지

CKK와 Marugoto의 trip/price records에서는 Tsushima 현지교통비가 null/unverified로 정리되었지만, 역사적 scenario subtotal에는 여전히 legacy ¥3,500이 들어 있다.

- CKK A/B/C: `localYen=3500`, `yenSubtotal`에 포함.
- Marugoto A/B/C: `localYen=3500`, `yenSubtotal`에 포함.
- `legacyLocalYenIncludedInPreservedTotal=3500`로 이력이 명시되어 있다.
- 이 금액은 확인된 교통비도, CKK 배송료도 아니다.
- 기존 15개 산식·총액을 보존한 점은 확인했지만, 이 여섯 총액은 현재 기준으로 비교 가능한 확정 총비용이 아니다.

보존 원칙상 Muse 원본 레코드를 소급 변경하거나 삭제하지 않는다. canonical adapter/정규화 계층에서 별도 필드로 처리해야 한다. 예: `legacyHistoricTotal`, `unverifiedIncludedAmountYen`, `currentKnownSubtotal`, `totalUsableForComparison=false`. 실제 총액에서 제외한 값과 제외 사유를 새 파생값으로 기록하고 기존 값은 원본 이력으로 보존한다.

## 3. 3팀 공통 약값 대조

Pickle의 218개 병원/654개 scenario subset과 Muse의 7 branch IDs/15 scenario summaries를 비교했다. Slim은 Pickle chain-level `slim_clinic`와 Muse branch IDs를 `canonicalProviderId`로 연결하되 branch-specific trip data는 별도로 남겼다.

| Provider | Scenario | Pickle medicine price | Muse medicine price | GPT cross-audit |
|---|---|---:|---:|---|
| Baba Total Care | A | ¥72,000 | ¥72,000 | 일치, 공식 2펜 박스 ×6 환산 |
| Lapis Tenjin | A | ¥81,000 | ¥81,000 | 일치, 공식 4펜 ×3 환산 |
| Lapis Tenjin | B | ¥99,000 | ¥99,000 | 일치, 공식 4펜 ×3 환산 |
| MIL Osaka | A | ¥88,000 | ¥88,000 | 일치, 공식 방문객 12펜/6박스 가격 |
| MIL Osaka | B | ¥118,000 | ¥118,000 | 일치, 공식 방문객 12펜/6박스 가격 |
| MIL Osaka | C | ¥146,000 | ¥146,000 | 일치, 공식 box prices 구성 합산 |
| CKK Online | A | ¥64,500 | ¥64,500 | 일치, 공식 12펜 패키지 |
| CKK Online | B | ¥82,500 | ¥82,500 | 일치, 공식 12펜 패키지 |
| CKK Online | C | ¥93,500 | ¥93,500 | 일치, 공식 구성가 합산 |
| Marugoto | A | ¥70,500 | ¥70,500 | 일치, 공식 가격표에서 12펜가 확인 |
| Marugoto | B | ¥92,500 | ¥92,500 | 일치, 공식 가격표에서 12펜가 확인 |
| Marugoto | C | ¥114,500 | ¥114,500 | 일치, 10mg 4펜 + 12.5mg 8펜 구성 합산 |
| Slim provider | B | ¥111,600 | ¥111,600 (Nagoya/Osaka) | 공통 사업자 약값 일치 |
| Slim provider | C | ¥140,600 | ¥140,600 (Nagoya/Osaka) | 공통 사업자 혼합 구성가 일치 |

Coverage limitation:
- Muse는 15개 scenario: Baba A, Lapis A/B, MIL A/C, CKK A/B/C, Marugoto A/B/C, Slim Nagoya B/C, Slim Osaka B/C.
- 따라서 Baba B/C, Lapis C, MIL B 및 Slim A는 Muse 15건과 직접적인 scenario-level join 대상이 아니다. Pickle의 데이터가 있어도 Muse가 동일 scenario를 조사했다고 간주하지 않는다.
- Slim은 공통 사업자 가격을 연결할 수 있지만, Osaka route evidence를 Nagoya 지점에 전이하지 않는다.
- 위 약값의 일치가 처방 수량·재고·예약·배송 가능성 또는 실제 결제 가격의 일치를 뜻하지 않는다.
- Pickle의 Marugoto A/B/C price-verification entry는 Pickle layer에서 `pickle_cost_backfill`로 표시되어 있었다. GPT/Muse가 공식 페이지 구성가를 별도로 확인한 사실을 근거로 canonical evidence provenance를 공식 페이지/derived component로 재기록할 수 있지만 Pickle 원본 evidenceType을 소급 덮어쓰면 안 된다.

## 4. 비용 항목 및 총액 비교 — 숫자 합산 금지

동일 약값이어도 비용 단위·누락 범위·route basis가 달라 Muse의 `totalKrwExclCert`와 Pickle cost-gap records를 같은 총액으로 비교할 수 없다.

| Provider | 비용 대조에서 확인한 차이 | 통합 시 처리 |
|---|---|---|
| Baba | Muse A 합계에는 약값·진찰료·후쿠오카 공항선 ¥520이 들어감. Pickle는 별도 clinicLocalTransfer ¥420 estimated, FUK local transit ¥520, 숙박 ¥14,895 listing_observed, 국제운임 listing_observed 등을 각각 분리 | 항목별·경로별 보존. 숙박·현지 이동·증명서·운임을 Muse subtotal에 임의 합산하지 않음 |
| Lapis Tenjin | 약값·진찰료 일치. Pickle에 처방증명서 ¥3,000 및 local transfer·숙박·운임 정보가 별도 존재. 증명서 필수/선택은 확정하지 않음 | certificate mandatory status unconfirmed 유지. 교통/숙박을 동일 시나리오로 정규화하기 전 총액 비교 금지 |
| MIL Osaka | 약값 A/B/C 일치. Pickle는 clinic pickup 경로 배송료 0과 호텔배송 ¥2,200(6박스 이하)/¥3,300(7박스 이상)를 분리; Muse A/C는 공항-난바 ¥1,940과 다른 운임 관측가를 사용 | `pickupPathId` 별도. 호텔배송과 병원방문 이동비를 섞지 않음. 현지 추가 병원 접근 비용은 별도 미확인 |
| CKK Online | Pickle: 냉장배송 ¥2,000, 실제 수령 도시/현지교통/항공/숙박은 미확인. Muse: 쓰시마 배 후보 ¥83,000 + 서울-부산 KTX ¥108,800 및 legacy local ¥3,500를 합계에 포함 | 쓰시마 배송/수령 가능성·시간표·도착 장소가 확인될 때까지 Muse 경로와 총액은 후보/비교불가. ¥3,500은 쓰시마 교통비나 쓰시마 배송 추가요금으로 사용 금지 |
| Marugoto | Pickle: 배송·수령 도시/현지교통/항공/숙박을 미확인으로 둠. Muse: CKK와 같은 쓰시마 경로 후보 및 legacy ¥3,500 포함 | Tokyo online-provider와 Tsushima destination 구분. 공식 배송 포함 가격표는 Tsushima 배송 가능 보증이 아님. 배송지·수령·배송일 검증 전 total unusable |
| Slim | 약값 B/C 일치. Pickle는 KIX/Osaka chain-level daytrip route. Muse는 Nagoya·Osaka branches 각각 별도 route/fare를 제시 | 공통 사업자 가격만 공유. Osaka KIX 시간표를 Nagoya NGO 지점에 복사하지 않음. certificate ¥3,300 conflicting 유지 |

추가 cost integrity:
- Baba·Lapis의 clinicLocalTransfer와 airport↔city `japanLocalTransport`는 다른 구간일 수 있다. source/route 확인 전 자동 중복제거 또는 합산 금지.
- Pickle scenario status는 공통 scenario에서 Baba A/B/C partial, Lapis A/B partial·C unpriced, MIL A/B/C partial, CKK A/B/C partial, Marugoto A/B/C partial, Slim A/B/C partial(사업자 단위)이다. 각 partial/unpriced의 missingCostTypes를 별도 보존한다.
- Muse 15개는 모두 partial이며 Pickle와 같은 11 cost type / same completeness semantics라고 가정하면 안 된다.
- 증명서 비용은 실제 의무 여부와 구분. Slim ¥3,300 conflicting, Baba ¥4,400 및 Lapis ¥3,000은 비용 게시 여부와 기본 필수 여부를 별도로 관리한다.
- `finalPrice=null` 및 실제 결제 0건 유지.

## 5. 여행 실행 가능성 비교

Pickle latest:
- 436 clinic scenarios / 31 corridors.
- pending 316 / conditional 98 / infeasible 20 / feasible 2.
- 귀국편 departure/arrival 미확인 상태에서 feasible로 남은 시나리오 0.
- 2 feasible은 2027-03-03 Osaka/KIX daytrip 후보 2건(MIL Osaka, Slim Clinic chain-level); `actuallyBookable=unverified`이므로 실제 예약·운항을 보장하지 않는다.

Muse latest:
- 15 selected scenarios, pending 3 / conditional 12.
- 모든 15 records에서 `returnTimeConfirmed=false`.
- `actuallyBookable=unverified` 전체.
- 일부 conditional records에는 exact time/route text가 있으나 해당 일자의 실제 편 운항·좌석·예약 가능이 확인되지 않았다.

Comparison:
1. Baba/Fukuoka: Pickle pending (return time missing); Muse pending. Broad agreement.
2. Lapis/Fukuoka: Pickle pending; Muse conditional while its route record has returnTimeConfirmed=false and return time missing. Canonical schedule rule should be pending until return leg is observed sufficiently to calculate arithmetic feasibility.
3. MIL Osaka: Pickle KIX route has outbound 07:30–09:15 and return 18:00–20:15, arithmetic feasible; Muse carries a different observed selection-screen route MM712/MM709 with 07:30–09:15 and 18:10–20:15 and fare ¥? / KRW 303,200, labelled conditional. Different observed itinerary and quote time; do not merge as the same fare or booking. Store separate candidate legs and evaluate arithmetic against route-specific assumptions.
4. Slim Osaka: Pickle chain-level route is Osaka/KIX 07:30–09:15 / 18:00–20:15; Muse Osaka branch route has separate selection-screen quote and 18:10 return. Same city/rough time window, not the same booking record; compare only after route-leg canonicalization.
5. Slim Nagoya: Muse B/C pending with no return times. Pickle's `slim_clinic` day-trip is Osaka/KIX, not Nagoya; it does not prove Nagoya feasibility.
6. CKK/Marugoto: Pickle treats online-provider location and delivery/pickup endpoint as unresolved; CKK/Marugoto daytrip candidates pending. Muse uses an unverified Busan–Tsushima ferry/transport hypothesis and labels scenarios conditional. Tsushima is not either provider's clinic location. Until destination delivery/pickup is confirmed and both ferry legs/date-times are grounded, that candidate route should not enter a feasible comparison.

Canonical rule recommendation:
- Separate `timeObserved`, `operatingDayVerified`, `seatBookable`, `returnTimeConfirmed`, and `actuallyBookable`.
- A listed route with exact departure/return times can support `arithmeticFeasible=true` under explicit assumptions even when real seat/weekday is unverified; bookability must remain unverified.
- Missing return leg/time or unresolved delivery endpoint means `pending`, not `feasible`. `conditional` should mean that timing is assessed but a named non-timing condition remains (for example appointment slot, stock, physician approval, or exact pickup condition).
- Never reuse a route-level verdict from one clinic city/branch for another.

## 6. Evidence and source provenance decision

### Adopt as supported/consistent
- Common drug-price numeric observations listed in §3 where amount, dose, pens, and composition match.
- MIL visitor price page for 12-pen plans A/B and published box prices used for C derivation.
- CKK A/B official 12-pen prices and C derived composition; official refrigerated shipping ¥2,000 for the 3-month delivery range. Tsushima specific delivery not yet proven.
- Marugoto official page: A/B prices and C component sum; C must stay `derived_component_sum`, not official single bundle.
- Slim general provider price basis and official monthly 4-pen page; derived 12-pen/mixture calculations; separate certificate conflict.
- Pickle broad clinic coverage and structured cost/trip gaps as the primary exhaustive candidate set, not a claim that all records are verified.

### Preserve as unverified/conflicting
- All final paid prices.
- Clinic reservation slots, live stock, exact prescribing quantity / physician decision.
- Lapis visitor eligibility; Baba additional mandatory fees; certificate obligation for Baba/Lapis.
- Slim certificate necessity (official FAQ vs onsite form/experience conflict).
- CKK/Marugoto Tsushima delivery, collection and onward travel.
- Current international fares, day-of-week operation and actual booked return segments.
- Hotel cold-chain suitability.
- Any route leg lacking date-specific departure and return data.

## 7. Canonical integration recommendation (not an instruction to merge now)

1. Keep Pickle and Muse source files unchanged in their own namespace; keep GPT audit reports separately.
2. Use Pickle's 218-clinic/654-scenario coverage as the broad candidate index. Attach Muse's 15 matching records by normalized provider + scenario + branch + path key. Do not duplicate clinics or scenarios where the keys are identical.
3. For Slim, `canonicalProviderId=slim_clinic`; preserve `branchId=slim_nagoya` / `slim_osaka`. Price may be provider-level when the official source applies across branches; route, schedule, availability and location are branch-level.
4. Add a cost provenance object for each numeric value: `amount`, `currency`, `costType`, `evidenceStatus`, `sourceUrl`, `checkedAt`, `priceType`, `pathId`, `includedInSubtotal`, `exclusionReason`. Distinguish official amount, derived amount, listing quote, estimate, backfill, and unknown.
5. Add a subtotal quality contract: `completenessStatus`, `missingRequiredCostTypes`, `unverifiedIncludedAmount`, `totalUsableForComparison`, `finalPrice`. Historical totals containing unverified amounts may be retained as historic totals but must not populate current comparable totals.
6. Keep optional or conflicting certificate fees outside the base minimum unless source evidence confirms mandatory applicability. Show a separate optional/add-on amount or scenario.
7. A `complete` total requires every required cost component, same route dates/mode/party count, current quote evidence and applicable clinic/pickup path. If any required component is unverified, no confirmed lowest-cost ranking.
8. Route-level join key must include date, origin, destination, mode, outbound leg, return leg, quote source, checkedAt and party/baggage scope. A corridor label or same city is not a join key.
9. Do not edit canonical `data/`, app loader/UI, APK, or main until coordinator approval of the shared schema and adoption list.

## 8. Overall judgement

- Muse's five correction requests are reflected in current source records.
- The shared medicine-price evidence is broadly consistent for the overlapping scenarios.
- The Muse 15-record sample is not the same universe as Pickle's 654-scenario coverage, so it cannot replace or override Pickle's larger dataset.
- The travel totals are not yet mutually comparable; CKK/Marugoto Tsushima route and legacy ¥3,500 carry-forward are the strongest blockers.
- No team has demonstrated actual bookability or an actual paid final price.
- All three PRs remain OPEN and main merge remains HOLD pending normalized canonical schema, explicit adoption list, and total-cost completeness rules.
