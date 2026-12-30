# GPT 독립 조사팀 4대 기능 v1.2 — 2026-12-30 보완

- checkedAt: 2026-12-30T12:00:25+09:00
- PublicData main SHA: 129805b5acb9d761446fd21fbb217ac10d713993
- 최신 공통 지침 원문, data/manifest.json, japan-mounjaro-public-sync.json 및 두 저장소 구조 확인.

## 의사결정 질문
외국인 여행자 처방에 관한 최신 정부 입장, 공급관리 범위, 최신 제품 안전성 개정이 A/B/C 12펜 원정 가정에 미치는 영향을 확인했다. 기존 회차 대비 변동 가능성이 높은 정책·공급·안전성 항목을 우선 확인했으며, 개별 병원·재고·예약·운임은 별도 검증 없이는 승격하지 않았다.

## 신규 공식 관찰
1. **MHLW 2026-12-01**: 외국인 여행자에게 일본 체류 중 필요한 양을 처방하고, 귀국 후 사용 목적의 과도한 기간 처방은 환자 안전 관점에서 적절하지 않다는 장관 입장. 이는 법률상 일률적 금지나 정량 펜 상한이 아니다. https://www.mhlw.go.jp/stf/kaiken/daijin/0000194708_00997.html
2. **MHLW 2026-12-08**: 외국인 여행자에게 처방하는 의료기관이 전국에 존재한다고 설명하고 실태 파악과 추가 대응 검토를 지속한다고 밝혔다. 특정 병원의 현재 접수·처방을 입증하지 않는다. https://www.mhlw.go.jp/stf/kaiken/daijin/0000194708_01002.html
3. **Tanabe Pharma / Japan Eli Lilly 2026-11-09**: 부적절 처방이 의심되는 조직·시설에 대한 공급 재검토를 포함한 적정사용 조치를 공지. 전국 일괄 출하중단 공지는 아니다. https://www.tanabe-pharma.com/ja/news/rel_261109.html
4. **PMDA 2026-12-23**: Mounjaro/tirzepatide 첨부문서 2026년 12월 개정 제12판 확인. 보관 2–8°C. 안전성 개정은 처방 자격·가격·재고를 입증하지 않으며 NAION 인과관계는 확립되지 않았다고 구분한다. https://www.pmda.go.jp/PmdaSearch/iyakuDetail/ResultDataSetPDF/530471_2499422G1024_1_12

## F1~F4
- F1 신규 관찰 3건, 모두 single_source. 동일 비교키의 Pickle/Muse 원문 관찰을 확보하지 못해 consistent/conflicting으로 분류하지 않았다.
- F2 A/B/C 모두 partial, complete 0. 약값·진료·필수 수수료·교통·숙박·냉장/수령을 동일 날짜와 조건으로 재검증하지 않았다.
- F3 A/B/C 모두 pending, feasible 0. 왕복 예약·진료 슬롯·방문객 적격·의사 승인·재고·냉장 인계를 하나의 시간표로 확인하지 못했다.
- F4 신규 가격단계 관찰 0. 광고가·체크아웃가·최종 결제·실제 지출을 새로 확인하지 않았다.

## GitHub 기준 및 역할 경계
- main SHA: 129805b5acb9d761446fd21fbb217ac10d713993; manifest generatedAt 2026-12-30T11:30:28+09:00; clinics 218, priced 116, routes 73; complete total-cost clinics 0.
- GPT history: clinicVerifications 63, priceHistory 38, researchHistory 41, sourceHistory 68.
- sync JSON은 601-byte 안내 스텁이며 전체 데이터는 manifest split 구조에 보존.
- Pickle #34 closed/not merged; Muse #38 closed/not merged; GPT #39 closed/not merged; GPT #37 open/mergeable false; GPT #60 closed/not merged.
- Pickle 최신 정기 PR #61 open이며 main 미병합. 그 데이터는 GPT 독립 관찰로 복사하지 않았다.

## 미확인 및 다음 검증
날짜별 왕복 예약 화면·수하물·필수수수료, 병원별 비거주자 정책·진료 장소·의사 승인·용량별 재고, 냉장 배송·호텔/영업소 수령 시각, 서울 자택 출발·귀가까지의 모든 이동 및 숙박을 같은 조건으로 확인해야 한다.

## 보존·보안
GPT 전용 경로에만 신규 제출. 타 팀 namespace, canonical data, main의 기존 데이터, 앱 코드/UI/loader/APK는 변경하지 않았다. 개인 데이터·예약번호·영수증·결제정보·토큰·API키는 포함하지 않는다. 총괄의 최종 채택·통합·main 병합·앱 반영 판단 대기.
