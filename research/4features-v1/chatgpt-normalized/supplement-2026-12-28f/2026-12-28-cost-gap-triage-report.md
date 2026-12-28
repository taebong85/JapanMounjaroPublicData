# GPT 독립 감사 — 15개 공통 시나리오 비용 공백 분류

- 확인 시각: 2026-12-28T12:59:15+09:00
- 기준 main: 7219734e21d0f8b7f8ac88c0b70a671d478f5066
- 입력: GPT 정규화 crosswalk 171개 비용구성 레코드, 15개 공통 시나리오
- 이 보고서는 비용 누락의 의미를 설명하는 분석 자료이며 Pickle/Muse 원본이나 기존 정규화 파일을 수정하지 않는다.

## 1. 가장 중요한 구분: 비용 항목이 미확인이라는 것과 비용이 발생한다는 것은 다르다

15개 시나리오의 clinicMandatoryFee는 모두 amount=null / unverified였다. 메모는 진찰료 외 별도 필수 수수료가 공식 자료에서 확인되지 않았다고 기록한다. 이는 추가 비용이 실제로 존재한다는 증거가 아니다. 다만 해당 병원이 '진찰료와 약값 이외 필수 비용이 없다'고 완전한 비용 구성을 공식적으로 보증한 것도 아니다. 따라서 이 필드는 검증용 빈칸이며, 실제 청구액으로 합산하지 않는다. 무료/0엔으로 단정하지도 않는다.

## 2. 미확인 항목 분포

| 비용유형 | 미확인 시나리오 수 | 범위 |
|---|---:|---|
| clinicMandatoryFee | 15 | 15개 공통 시나리오 |
| localTransfer | 12 | 15개 공통 시나리오 |
| japanLocalTransport | 6 | 15개 공통 시나리오 |
| lodging | 6 | 15개 공통 시나리오 |
| certificate | 3 | 15개 공통 시나리오 |

## 3. 클리닉별 해석

- CKK ONLINE A/B/C: Tokyo는 서비스 제공자 위치이지 환자의 방문 목적지가 아니다. 쓰시마 냉장 수령처가 아직 승인되지 않았으므로 수령지 현지 이동·숙박비는 모두 미확인. 과거 Muse ¥3,500은 local transport로 사용할 수 없다.
- Marugoto A/B/C: 온라인 클리닉 배송모델이다. 실제 냉장 수령 주소, 쓰시마 배송수용, 수령자, C 혼합 주문 가격, 증명서 정책이 미확인. 따라서 일본 현지 이동·숙박은 실제 수령 루트가 정해질 때까지 null.
- Baba A: 초진료·약값은 공식 자료로 산출 가능하나, 실제 병원 방문일의 병원 주변 이동비·실재고·증명서 현재 조건 등이 남는다.
- Lapis A/B: 해외 거주자 초진료 ¥4,000, 증명서 선택 ¥3,000이 공식 확인됐다. 병원까지의 마지막 구간과 교통 예약비가 남는다.
- MIL A/C: 쓰시마 배송은 중단됐지만 오사카 병원 직접 수령은 별도 경로로 존재한다. 따라서 병원까지의 역/도시 구간은 필요하나, 호텔 배송료를 대면 수령 시나리오에 동시에 더하면 안 된다. C의 예치금은 잔금 차감 선결제이며 추가 약값이 아니다.
- Slim Nagoya/Osaka B/C: 증명서 ¥3,300은 현행 공식 가이드 기준 mandatory. 공항-도시 구간 요금과 병원 정문까지의 추가 구간은 별도 비용이므로 서로 대체할 수 없다.


### Last-mile transfer nuance

The crosswalk has 12 localTransfer entries with null/unverified amounts and 3 estimated-only observations: Baba A ¥420 and Lapis A/B ¥520. These three amounts were carried out of historic lodging extraTransfer fields as estimates, not official fares. The 9 in-person scenarios (Baba, Lapis, MIL and Slim) therefore contain six null/unverified values and three estimates, while CKK/Marugoto delivery scenarios have six unresolved actual receiver/local-transfer situations.

Current certificate-policy unknowns after the latest official-page refresh: Marugoto A/B/C and Baba A (four scenarios). The crosswalk's null certificate amount count remains three because Baba's older ¥4,400 historical value is retained; it must not be mistaken for a verified current fee or mandatory policy.

## 4. 운임 및 현지 이동의 비교 조건

국제 운임은 각 팀의 서로 다른 관찰시점·출발공항·날짜·귀국편·수하물 조건을 가진 listing observation 또는 carry-forward 값이다. 출국과 귀국의 동일한 날짜·구간·운항편·필수수수료·수하물·실제 결제 화면이 확인되기 전에는 Pickle와 Muse의 금액을 합치거나 더 싼 금액을 대표값으로 선정하지 않는다.

서울 출발 공항까지의 이동비는 자택-역/공항의 실제 출발점과 터미널이 정해져야 한다. 일본 공항-도시 이동비는 병원까지의 마지막 구간을 포함하지 않을 수 있다. 따라서 city transfer와 clinic last-mile transfer를 분리한다.

## 5. 증명서의 최신 기준

- CKK: 처방 증명서 및 진료명세서 발급 불가. 영수증 PDF만 가능. unavailable은 무료가 아님.
- Lapis: 발급 희망 시 ¥3,000. optional, 기본 최저가 제외.
- MIL: 일반 ¥5,500, 요청 시 발급. 한국인 한정 캠페인은 4박스 이상과 결제수단 요건을 충족할 경우 1부 무료. optional, 자동으로 무료 처리하지 않음.
- Baba: 과거 ¥4,400 관찰을 보존하지만 현재 공식 페이지에서 재확인되지 않음. 현행 policy/amount unknown.
- Slim: 최신 공식 안내상 처방받는 모든 사람에게 필수, ¥3,300. 과거 현장 경험과 상충하는 기록은 그대로 보존하고 현행 정책/과거 이력 구분.
- Marugoto: 현행 공식 페이지에서 발급 여부·금액 확인 불가. unknown.

## 6. 총비용·순위 결정

현재 15개 공통 시나리오 중 complete comparable total은 0건이다. 모든 finalPrice는 null이며 실제 예약 가능 여부는 unverified로 유지한다. 확인된 약값·진찰료·배송 소계는 비용 구성의 일부일 뿐 여행 전체 비용이 아니다. 모든 필수 이동·수령·예약조건이 동일한 날짜와 진료 방식으로 확인되기 전에는 확정 최저가 순위를 생성하지 않는다.

## 7. 다음 검증 우선순위

1. 대면 방문 9개 시나리오의 도시/역-병원 마지막 구간 교통비 및 실제 이동편.
2. CKK/Marugoto 수령 주소 확정 및 냉장 배송 수용 가능 여부; 그 후 주소 기준 이동·숙박 확인.
3. 병원별 별도 필수 수수료 공개 여부를 구체적으로 확인하되, 발견되지 않으면 unknown/unconfirmed 상태 유지.
4. 날짜별 국제운임 최종 체크아웃 화면·필수 수수료·수하물·좌석 확인.
5. 예약·재고·의사 처방 승인 전 complete / ranking 금지.