# 한국어↔일본어 통역 데이터 통합 조회·필터 설계 v1.0

- 작성: GPT 총괄 검토
- 기준 main 커밋: 812c9a2320543af1253cb8764b87c2dd0a6857bf
- 목적: Pickle · Muse · GPT 독립 통역 데이터의 원본을 보존하면서 앱에서 일관된 검색·표시·안전 필터 제공
- 범위: 설계 명세 및 검증 기준만 포함. 앱 코드, 원본 통역 JSON, APK, 병원·교통 데이터는 변경하지 않음.

## 1. 결정 사항

1. 세 팀 원본은 계속 분리 보존한다. 원본 파일을 합쳐 하나의 마스터 JSON으로 덮어쓰지 않는다.
2. 앱이 읽을 때 공통 런타임 모델로 정규화한다. 정규화 결과는 원본이 아닌 파생 조회 모델이며, 원본 ID·팀·출처·검증 상태를 반드시 함께 보존한다.
3. 기본 통역 결과에는 verified_official 및 verified_usage만 허용한다. pending, conflicting, rejected 또는 알 수 없는 상태는 기본 검색·음성 출력에서 제외한다.
4. 공식 근거 확인과 공식 번역문은 다른 개념이다. verified_official은 근거 문서/공식 용어 확인을 뜻하며, 일본어 문장 자체가 기관의 공식 번역문이라는 뜻으로 표시하지 않는다.
5. 서로 다른 일본어 번역은 자동으로 하나를 정답으로 선택하거나 충돌로 판정하지 않는다. 맥락·격식·위험도를 함께 보여 주며 원본 기여팀을 유지한다.
6. 이 설계의 데이터 승인 여부와 실제 앱 반영은 별도 코드 변경·실기기 검증을 거쳐 진행한다. 이 PR은 앱 동작이 구현되었다고 주장하지 않는다.

## 2. 현재 입력 데이터 기준선

main에 보존된 독립 원본은 다음과 같다.

| 팀 | 원본 경로 | 문장 | 별도 테스트 | 출처 구조 |
|---|---|---:|---:|---|
| Pickle | research/interpretation-v1.1/pickle/interpretation-phrases.json | 143 | 32 | sources.json 35건 |
| Muse | research/interpretation-v1.1/muse/muse-interpreter-v1.1.3.json | 55 | 독립 JSON 테스트 파일 없음 | sources-v1.1.3.md 및 validation 보고서 |
| GPT | research/translations/gpt/ja-ko-medical-translation-v1.1.json | 30 | practicalTests 10 | official-sources-v1.1.md |

합계 228개 원본 문장이다. 이는 중복 제거 수가 아닌 원본 레코드 수다.

현재 상태 기준:
- Pickle: verified_official 74, verified_usage 62, pending 3, conflicting 2, rejected 2.
- Muse: verified_official 13, pending 42.
- GPT: verified_official 11, verified_usage 18, pending 1.
- 기본 사용 가능 후보는 178개(공식 근거 확인 98 + 사용 표현 검수 80)이며, 미확인·상충·거부 50개는 조사 영역에만 둔다.
- 178개 승인 후보 중 riskLevel 합계는 low 13, medium 53, high 79, critical 33이다. 위험도는 승인 상태를 대신하지 않는다.
- 현재 원본 간 완전 일치(한국어+일본어 본문 모두 일치) 쌍은 Pickle↔Muse 5쌍이다. 이 중 Muse의 pending 2쌍은 기본 결과에서 제외되어 현재 승인 후보의 동일 문장 묶음은 3쌍이다.

위 수량은 입력 버전의 스냅샷이다. 신규 데이터가 추가되면 원본을 다시 읽고 계산해야 하며 숫자를 코드에 상수로 고정하지 않는다.

## 3. 런타임 공통 레코드

앱 내부에서만 다음 논리 필드로 변환한다.

| 공통 필드 | 의미 | 처리 |
|---|---|---|
| recordKey | 원본을 고유하게 식별하는 키 | sourceAgent + ':' + phraseId |
| sourceAgent | pickle / muse / gpt | 원본 값 보존 |
| sourcePhraseId | 팀별 phraseId | 원본 ID 그대로 보존 |
| koreanText | 한국어 원문 | 원본 korean |
| japaneseText | 일본어 본문 | 원본 japanese |
| alternativeJapaneseTexts | 일본어 대체 표현 배열 | 배열은 그대로, 문자열은 1개 배열로 감쌈 |
| directions | ko_to_ja / ja_to_ko 배열 | 팀별 별칭을 공통 enum으로 변환 |
| categoryGroup | 공통 상위 분류 | 아래 category mapping 사용 |
| sourceCategory | 원본 category | 원본 값 보존 |
| riskLevel | low / medium / high / critical | 원본 enum 보존 |
| verificationStatus | verified_official / verified_usage / pending / conflicting / rejected | 원본 enum 보존 |
| sourceType | 팀별 출처 유형 | 공통 enum으로 뭉개지 않고 원본 값 보존 |
| sourceUrls | 근거 URL 배열 | sourceUrl + additionalSourceUrls 및 팀별 출처 레지스트리 참조 |
| japaneseReading | 일본어 읽기 | null 또는 누락이면 생성하지 않고 미표시 |
| usageNote, context, evidenceNote | 사용 맥락·주의·근거 | 원본 내용을 그대로 보존 |
| checkedAt | 확인 시각 | 원본 ISO 8601 값 보존 |
| backTranslationKorean | 역번역/검수 참고 | Muse 필드가 있을 때만 별도 보존. koreanText를 대체하지 않음 |
| productionEligible | 일반 통역 화면에 노출 가능한지 | 아래 fail-closed 규칙으로 계산 |

정규화는 표시·검색 편의만을 위한 것이다. 정규화된 필드에서 원본 JSON을 역으로 재작성하지 않는다.

### 3.1 방향 정규화

- Pickle: bidirectional → directions = [ko_to_ja, ja_to_ko]; ko_to_ja / ja_to_ko는 해당 방향 하나만 설정.
- Muse: ko-ja → ko_to_ja; ja-ko → ja_to_ko.
- GPT: ko_to_ja / ja_to_ko 값 그대로 사용.
- 알 수 없는 direction 값이나 빈 direction은 productionEligible=false로 둔다.
- bidirectional 레코드는 하나의 원본 recordKey로 유지하고, 방향별 검색 인덱스 두 곳에서 참조한다. 원본 문장 자체를 복제하지 않는다.

### 3.2 일본어 대체 표현 정규화

- Pickle·GPT 배열은 그대로 유지한다.
- Muse 문자열은 빈 문자열이 아닐 때 한 요소 배열로 변환한다.
- null/빈 값은 빈 배열로 바꾼다.
- primary japanese와 alternativeJapanese는 서로 다른 우선순위로 검색한다. 대체 표현을 primary 본문처럼 덮어쓰지 않는다.

### 3.3 출처 정규화

- sourceUrl과 additionalSourceUrls를 sourceUrls 배열로 투영한다.
- Pickle의 sources.json은 sourceUrl과 URL 기준으로 연결해 verificationMethod/direct_fetch 또는 search_excerpt 같은 추가 메타데이터를 붙일 수 있다.
- Muse와 GPT의 Markdown 출처 목록은 원본 문장에 연결된 URL·evidenceNote를 참조한다. 문서에 적혀 있다는 이유로 direct_fetch 상태를 임의로 부여하지 않는다.
- sourceType과 verificationStatus는 별도 필드다. 공식 기관 URL이 있다고 모든 문장 문구가 공식 번역이 되는 것은 아니다.
- sourceUrls가 비었거나 유효하지 않은 URL만 남은 레코드는 기본 통역에서 제외한다.

## 4. 공통 카테고리

앱 필터에는 다음 상위 분류를 사용한다.

- hospital: 병원 용어·접수·처방 문의·예약·진료·비용·재고·배송·증명서.
- mounjaro_safety: 제품명·성분·용량·키트·투여 주기·보관·동결·온도 관리.
- travel_customs_airline: 일본 입국·한국 귀국·세관·항공·기내 반입·보냉제·공항.
- caution_mistranslation: 오역 위험·부정·수량·조건·예약확정 등 의미 반전 주의.
- other: 신규 원본 category가 매핑표에 아직 등록되지 않은 경우. 검색에서 숨기지 않되 상위 분류 미분류로 표시한다.

팀별 원본 category는 sourceCategory로 계속 보여 주고, mapping JSON을 통해 공통 분류를 부여한다. 신규 category를 발견했다고 추측으로 매핑하지 말고 other로 fail-safe 처리 후 검토한다.

## 5. 검증 상태 및 기본 노출 규칙

### 5.1 기본 통역 화면

productionEligible은 아래 조건을 모두 만족할 때만 true다.

1. verificationStatus가 verified_official 또는 verified_usage.
2. koreanText와 japaneseText가 모두 비어 있지 않음.
3. sourceUrls가 하나 이상 있고, 최소 하나가 정상적인 https URL.
4. sourceAgent와 sourcePhraseId가 확인되며 recordKey가 중복되지 않음.
5. riskLevel 및 directions가 허용 enum 안에 있음.

그 외에는 기본 통역 결과에서 제외한다. 누락·신규 상태를 자동 승인하지 않는다.

### 5.2 상태 라벨

| 원본 상태 | 사용자 표시 | 기본 통역 | 음성 출력 |
|---|---|---|---|
| verified_official | 공식 근거 확인 | 허용 | 허용, 위험 문구 확인 절차 적용 |
| verified_usage | 사용 표현 검수 | 허용 | 허용, 위험 문구 확인 절차 적용 |
| pending | 미확인 | 제외 | 금지 |
| conflicting | 출처 상충 | 제외 | 금지 |
| rejected | 사용 금지 | 제외 | 금지 |
| 알 수 없는 상태 | 상태 미등록 | 제외 | 금지 |

verified_official을 '공식 번역'으로 표시하지 않는다. 표시는 '공식 근거 확인'으로 제한한다. verified_usage도 '공식 표현'으로 바꾸지 않는다.

### 5.3 조사 자료 보기

고급/조사 모드에서는 pending·conflicting·rejected를 회색 상태로 열람할 수 있다. 단, 일반 통역 결과와 시각적으로 분리하고 다음을 금지한다.
- 기본 추천 결과에 포함
- 자동 음성 출력
- 복사/전송을 기본 활성화
- 위험 문구가 검증된 표현인 것처럼 표시

conflicting은 한 레코드 안의 명시적 출처 충돌 상태다. 단순히 여러 팀이 같은 한국어에 서로 다른 자연스러운 일본어를 제시했다는 이유만으로 conflicting으로 바꾸지 않는다.

## 6. 위험도 안전 처리

위험도는 상태와 독립적으로 적용한다.

- low / medium: 승인 상태이면 일반 검색 결과로 노출.
- high: 승인 상태이면 노출하되 결과 카드에 주의 라벨과 usageNote를 함께 표시.
- critical: 승인 상태이어도 원문과 번역문, 숫자·단위·부정·조건을 나란히 보여 주고 사용자가 내용을 확인한 뒤 음성 재생/복사하도록 한다. 자동 음성 재생은 하지 않는다.
- high/critical의 수치·단위·부정어를 줄이거나 자연스럽게 바꾸면서 삭제하지 않는다.
- critical 약품 용량·보관·동결·통관 문구는 이 데이터만으로 처방, 반입 허용, 병원 재고 또는 콜드체인을 확정하지 않는다.
- 대체 일본어 선택 시에도 원본 riskLevel과 usageNote를 상속한다.

앱은 번역을 제공할 뿐 의료·법률·세관 판단을 대신하지 않는다.

## 7. 검색·필터·정렬

### 7.1 방향 우선 검색

- KO→JA: koreanText를 주 검색 대상으로 사용하고 japaneseText/alternativeJapaneseTexts를 출력한다.
- JA→KO: japaneseText와 alternativeJapaneseTexts를 주 검색 대상으로 사용하고 koreanText를 출력한다.
- usageNote/context는 낮은 가중치의 보조 검색에만 사용한다. 보조 문맥 검색 결과는 문장 본문과 혼동되지 않도록 표시한다.
- 일본어 읽기는 값이 존재할 때만 보조 인덱스로 쓴다. 읽기가 없다고 임의로 후리가나를 만들어 저장하지 않는다.

### 7.2 기본 필터

- 방향: KO→JA / JA→KO.
- 분야: 병원 / 마운자로·안전 / 여행·세관·항공 / 오역 주의 / 기타.
- 검증 상태: 기본값은 실사용 가능(verified_official + verified_usage). 조사 모드에서만 전체 상태를 선택할 수 있음.
- 출처 팀: 전체 / Pickle / Muse / GPT.
- 위험도: 전체 / low / medium / high / critical.

기본값은 실사용 가능이며 팀 필터는 전체다. 상태 필터를 사용자에게 숨기지 않되, 기본 화면은 승인 후보만 보여 준다.

### 7.3 정렬

1. 현재 방향의 본문 정확 일치
2. 현재 방향의 본문 시작 일치
3. 대체 표현 일치
4. 보조 문맥 일치

동일 매칭 점수 안에서는 verified_official을 verified_usage보다 앞에 둘 수 있지만, sourceAgent에 따른 임의 우선순위를 두지 않는다. 위험도는 정렬 점수가 아니라 안전 표시로 사용한다.

## 8. 중복·번역 변형 처리

### 8.1 정확히 같은 문장 쌍

한국어와 일본어 본문이 모두 같은 경우에만 화면상 같은 문장 그룹으로 묶는다. 비교 전 Unicode NFKC, 양끝 공백 제거, 연속 공백 축약만 수행한다. 구두점·숫자·부정어는 제거하지 않는다.

- 그룹은 화면에서 중복 노출을 줄이는 용도다.
- 각 팀 원본 recordKey, sourceAgent, 상태, sourceUrl, usageNote는 모두 보존한다.
- 한 팀의 상태가 다른 팀의 상태를 덮어쓰지 않는다.
- 그룹에 pending/conflicting/rejected 원본이 섞여 있으면 그 기여 기록을 조사 모드에서 따로 보여 준다.

### 8.2 같은 한국어, 다른 일본어

한국어 본문만 같고 일본어가 다른 경우에는 자동 병합하지 않는다. 예: '처방 가능 여부'의 일본어가 '処方の可否'와 '処方できるかどうか'처럼 다른 경우다. 맥락·격식·alternativeJapanese를 함께 보여 주고, 검수된 여러 표현을 사용자가 선택하게 한다.

유사 의미 문장, 대체 표현, 같은 category만으로 자동 중복 처리하지 않는다.

## 9. 테스트·검증 자료의 분리

- Pickle의 bidirectional-test-cases.json은 linkedPhraseIds를 통해 Pickle 문장에 연결한다.
- GPT의 practicalTests는 별도 테스트 세트다. 현재 test 항목에 phraseId 연결이 없으므로 category나 문구가 비슷하다는 이유로 개별 phrase의 테스트 통과로 간주하지 않는다.
- Muse의 validation-v1.1.3.md는 데이터 구조 검증 보고서다. 별도 문장별 테스트 케이스가 있는 것처럼 표시하지 않는다.
- 테스트 원본도 sourceAgent + testCaseId/testId로 namespaced 한다.
- 정적 문장/JSON 테스트 통과와 Android 실시간 음성인식·음성합성·실기기 통역 테스트를 분리한다. 정적 테스트를 런타임 PASS로 표시하지 않는다.
- 향후 개별 문장 테스트 커버리지를 표시하려면 phraseId 직접 링크가 있는 테스트만 인정한다.

## 10. 최신성 및 동적 사실의 경계

checkedAt은 번역 문장과 근거를 확인한 시각이지 현재 병원 재고·예약·배송·항공편·세관 정책이 지금도 유효하다는 보증이 아니다.

'현재 재고가 있나요?', '오늘 수령할 수 있나요?' 같은 문장은 질문을 번역하는 용도다. 앱은 문장 데이터만으로 실제 재고/수령 가능 상태를 표시하지 않는다. 날짜·가격·수량·정책을 사실로 답할 때에는 별도의 최신 공식 정보가 필요하다.

항공사별 안내(Peach, ANA 등)는 sourceUrl과 usageNote의 적용 범위에 명시된 항공사에만 한정한다. 특정 항공사 예시를 모든 항공사 공통 정책으로 표시하지 않는다. 일본 입국·한국 귀국·항공사 기내 반입은 서로 별개 영역이다.

## 11. 오류 시 fail-closed 동작

- 원본 JSON 파싱 실패, ID 중복, 필수 필드 누락, 알 수 없는 상태/방향/riskLevel, sourceAgent와 폴더 불일치, 출처 URL 없음: 해당 레코드는 기본 통역 인덱스에서 제외하고 진단 로그에 남긴다.
- 신규 category는 other로 보내되, 검증 상태/방향/출처 조건을 만족하면 검색 가능하다.
- 원본 파일을 자동 수정하거나 삭제하지 않는다.
- 데이터 업데이트 시 입력 커밋 SHA, 파일 경로, 문장 수, 상태 분포, 테스트 수를 함께 기록한다.

## 12. 현재 기준 적합성 및 승인 범위

현재 원본 기준으로:
- 228개 원본 문장 ID는 팀 namespace를 붙이면 충돌 없이 관리 가능.
- 승인 후보 178개는 sourceUrl과 방향, riskLevel이 존재해 기본 런타임 후보로 정규화할 수 있음.
- 조사 전용 50개는 일반 통역 결과에 자동 포함되지 않음.
- 정확한 한국어+일본어 본문 일치 5쌍은 화면에서만 묶을 수 있으며, 원본 228개는 모두 보존.
- Pickle 32개 테스트와 GPT 10개 테스트는 별도 체계로 유지하고 Muse validation 보고서는 데이터 검증 자료로 분리.

이 문서는 설계 명세다. 아직 앱 코드에 정규화기·검색 필터·음성 출력 가드가 구현된 것은 아니다. 구현 시에는 단위 테스트, JSON validator, 회귀 테스트, Android 실기기 KO→JA/JA→KO, 고위험 문장 TTS, 입력/출력 방향 오류 검증을 별도 수행해야 한다.
