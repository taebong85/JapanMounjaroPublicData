# GPT 독립조사 회차 복구 — 2026-12-30 야간 (재검증 보충자료)

- 원 조사 제출: 2026-12-30 23:59 KST 회차 / 자동화 run `e5f71a5e-49a8-8333-86a7-2426d90fcc05`
- 원 조사 실행 완료: 2026-12-30 23:57:04 KST (자동화 기록)
- 원문 보고서 본문: 현재 조회 가능한 자동화 이력에는 latest result만 노출되어 원문 복구 불가
- 재검증 방식: 독립 재조사(recoveryType=independent_reaudit)
- 실제 공식 근거 재확인 시각: 2026-12-31T19:13:26+09:00
- 기준 PublicData main: `878e25012f87ad3a778b773ca7017aca772668dd`
- 자료 경로: `research/4features-v1/chatgpt-normalized/supplement-2026-12-30-night-recovery-20261231/`

## 이번 재검증에서 확인한 공식 사실

### DMH Clinic (PDF 브랜드 표기; 기존 DMM Online Clinic과 canonical 연결은 보류)
공식 안내 PDF는 1세트를 1개월분·4펜으로 정의한다. 7.5mg 3세트는 ¥90,900, 10mg 3세트는 ¥115,500이며, A/B의 산술 구성은 각각 12펜이다. 초진·재진료는 무료, 배송료는 ¥550, 모든 가격은 세금 포함이다. 단기 여행자도 일본 체류 중 진료할 수 있지만 온라인 진료만 가능하고, 해외에서의 진료·한국 배송은 불가하다. 최대 3개월이나 의사가 실제 처방 여부와 수량을 정한다. 호텔 냉장배송은 호텔 사전동의·예약자명 일치·냉장 보관 가능 등 6개 요건을 충족해야 하고 배송 지연·호텔 수령 실패 위험이 있다. 영문 약제 증명서는 선택 발급 ¥5,000.  
출처: https://clinic.dmm.com/uploads/pdf/20261119/diet.pdf

주의: 기존 PublicData의 Pickle `dmm_online`은 DMM Online Clinic으로 저장돼 있고 기존 이용약관은 일본 국내에 위치한 사용자만 진료할 수 있다고 적혀 있다. 이번 PDF에는 DMH Clinic으로 브랜딩되어 있다. 운영자·서비스 동일성이 이 자료만으로 확정되지 않아 기존 DMM canonical 후보를 덮어쓰거나 가격을 교체하지 않았다. 이 PDF의 조건을 별도 provider 관찰로 유지한다.

### Revios Men's Clinic — 오사카 우메다 / 신사이바시
관광객 walk-in이 가능하며 여권을 지참해야 한다. 처방 여부는 의사 판단이다. 해외 거주자는 토요일 및 평일 17시 이후 온라인 예약은 불가능하지만 진료시간 중 walk-in은 허용된다고 안내한다. 영어·중국어·한국어 등 5개 언어 의료통역이 가능하다. 우메다 지점에만 7.5mg 3개월 공급가 ¥106,480(세금 포함)이 게시돼 있고, 신사이바시에는 7.5mg 가격이 표시되지 않는다. 3개월 가격의 펜 수는 명시되지 않아 12펜 패키지로 단정하지 않았다. 10mg·12.5mg 가격도 미게시. 초진·재진료는 무료이며, 의사 판단에 따라 추가 혈액검사 ¥5,280(세금 포함)가 발생할 수 있다.  
출처: https://revios.jp/en/mounjaro/mj-05/

### Japan Net Clinic — 도쿄 긴자
방문 예약 없이 walk-in 가능, 매일 진료(수요일 포함), 연말연시 운영시간을 게시하고 있다. 초진은 대면이며, 처방·수량·용량은 의사가 결정한다. 현장 수령만 가능하고 배송은 없다. 12주=12펜 패키지의 게시 약값은 7.5mg ¥104,247, 10mg ¥114,939, 12.5mg ¥147,015(세금 포함). 다만 페이지가 가격 확인일을 2026-11-08로 표시하므로 현시점 재가격은 미확인으로 남긴다. 페이지 재고표시는 2026-12-31 19:12 JST 기준 7.5mg 468펜, 10mg 124펜, 12.5mg 88펜이었다. 확인 재고에는 입고 예정 수량도 포함되며 예약만으로 재고를 확보하지 못하고, 의사의 처방도 보장되지 않는다. 외국인 비거주자 개별 처방 적격은 명시 보장되지 않아 unverified로 남겼다. 한국 주소가 검증되지 않을 경우 영문 처방전 비용 ¥4,849가 적용될 수 있고 초진료 ¥4,849가 별도로 게시되어 있다.  
출처: https://japannetclinic.com/en/mounjaro/

### Hiro Clinic — 기존 Muse 후보와 교차참조
공식 한국어 안내는 해외 거주자·방일 외국인 진찰료 ¥3,300(세금 포함)을 명시한다. 2.5mg ¥4,400, 5mg ¥6,480, 7.5mg ¥8,800, 10mg ¥10,900은 펜당 게시가다. 12펜(약 3개월)까지 처방될 수 있으나 용량·수량은 의사 판단이고 12펜 보장은 아니다. 클리닉 수령 무료, 일본 국내 냉장배송 ¥1,650(홋카이도·오키나와 ¥2,200), 호텔 배송은 사전 승낙이 필요하고 택배 영업소 보관은 불가하다. 영문 여행용 진단서는 ¥11,000 선택 발급이다.  
출처: https://www.hiro-clinic.or.jp/diet/ko/mounjaro/

### Medical Beauty Clinic Fukuoka (Tenjin)
2026-12-09 공식 공지는 국내 공급 불안정 및 도매 출하 중단을 이유로 외국인 여행객 대상 마운자로 처방·판매 및 신규 예약을 일시 중단한다고 명시한다. 재입고·처방 재개 시점은 미정이다.  
출처: https://www.mbcf.jp/

## F1~F4 정규화
- F1: 5 observations (single_source 4, unverified 1, conflicting 0). DMH의 provider identity, Japan Net의 비거주자 처방 적격은 확정하지 않는다.
- F2: 4 cost records (complete 0, partial 4, unpriced 0). DMH A/B는 공식 묶음가, Japan Net A/B는 12주 패키지 약값을 기록했지만 이동·여행 필수비용이 없어 전체비용은 null.
- F3: 9 clinic/scenario records (pending 8, infeasible 1). MBCF 여행객 처방은 공지상 중단; 그 외 후보도 날짜별 왕복편·예약·의사 승인·냉장 인계 미완료.
- F4: 8 official advertised-price observations; checkout/final/actualExpense는 모두 null.

## 중복 및 역할 경계
- 2026-12-31 오전 GPT PR #79의 Kajiyama, Ikegawa, Lipo Lab, Umeda, Amagi, MHLW 관찰을 복제하지 않았다.
- 기존 Pickle `dmm_online` 및 Muse `muse_hiro_hakata`는 canonical clinic 파일에서 수정하지 않고 교차참조만 남겼다.
- 모든 신규 자료는 GPT 전용 recovery supplement에만 추가한다. canonical clinics/prices/routes, Pickle/Muse namespace, App 소스·UI·APK는 변경하지 않는다.
- 모든 가격은 공식 게시가 또는 산술환산 단계이며 checkout/final/actual expense를 주장하지 않는다.
- 필수 비용 누락 시나리오의 total은 null/partial로 유지하고 최저가 순위에 편입하지 않는다.
- 개인정보·예약번호·여권정보·영수증·결제내역·API키·토큰은 포함하지 않는다.

## 조사 회차 복구 상태
원 12/30 야간 GPT 제출은 자동화 run 완료 및 사용자 제출 확인 사실을 유지한다. 원문 보고서 body가 현재 사용 가능한 run history 조회에서 노출되지 않아 이번 재검증 자료를 회차의 복구용 보충본으로 제출한다. checkedAt은 실제 재검증 시각이며 과거로 소급하지 않는다.
