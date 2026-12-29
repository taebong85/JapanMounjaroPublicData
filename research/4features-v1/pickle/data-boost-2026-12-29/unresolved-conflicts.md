# Pickle 4대 기능 데이터 보강 — 미확인·충돌 목록

## UNC-01 — 키레이패스 온라인 A/B 약값: 기존 Pickle 백필 91,400/116,000 vs 공식 페이지 138,470/163,310(単発 12본)·120,410/142,010(정기 12본)
- clinicId: `kireipas_online` · type: `value_conflict`
- 기존 main F2/F1은 pickle_cost_backfill 91,400(A)·116,000(B)·135,300(C), 출처 없음·unverified. 2026-12-29 공식 페이지에는 7.5mg 12본 単発 138,470엔·정기 120,410엔, 10mg 12본 単発 163,310엔·정기 142,010엔, 12.5mg 12본 194,360엔·정기 169,010엔. 기존 값의 근거를 공식 페이지에서 찾지 못함. C(혼합)는 공식 8본 가격이 없어 미확인 유지.
- 출처: https://online.kireipass.jp/diet/prod02-mounjaro/
- 처리 제안: 공식 게시값(単発·정기 구분)으로 교체 검토. 기존 값은 폐기 전에 provenance 확인 필요

## UNC-02 — こよみ 클리닉 가격 인하·가격 단위: 기존 81,500/123,500/145,000 → 공식 게시 3개월 단일 용량 79,500/121,500/151,500(12.5mg) 및 1개월(4펜) 27,000/41,000/51,000 — 혼합 C ¥143,000은 공식 패키지가 아닌 산술 계산값
- clinicId: `koyomi_clinic` · type: `value_conflict`
- 공식 Shopify 상품 JSON·공식 페이지 가격을 단위별로 구분한다. (1) 공식 3개월 단일 용량 상품 게시가: 7.5mg ¥79,500, 10mg ¥121,500, 12.5mg ¥151,500. (2) 공식 1개월(4펜) 게시가: 7.5mg ¥27,000, 10mg ¥41,000, 12.5mg ¥51,000. (3) 혼합 C 시나리오(10mg 1개월 4펜 + 12.5mg 2개월 8펜)의 ¥143,000은 공식 혼합 패키지 게시가가 아니라 산술 계산값(derived_component_sum)이다: 10mg 1개월(4펜) ¥41,000 + 12.5mg 2개월(8펜 = 4펜 ¥51,000 × 2 = ¥102,000) = ¥143,000. 공식 12.5mg 단일 용량 3개월 상품 게시가 ¥151,500은 별도 상품으로 혼합 C의 가격이 아니다. 기존 main F2 백필 81,500/123,500/145,000과 차이(2,000엔 또는 8,500엔)가 있다. 또한 해외 단기 방문객 최대 1개월(4펜) 제한(UNC-03)이 C에도 적용되어 C는 12펜·3개월 시나리오로 적용 불가(ineligible)이며, 적격성 확인 전까지 ¥143,000을 확정 게시가·실제 구매 가능 가격이나 완전한 여행객 총비용 후보로 승격하지 않는다.
- 출처: https://koyomi-clinic.com/products/%E3%83%9E%E3%83%B3%E3%82%B8%E3%83%A3%E3%83%AD-3%E3%83%B6%E6%9C%88%E5%88%86-75mg, https://koyomi-clinic.com/products/%E3%83%9E%E3%83%B3%E3%82%B8%E3%83%A3%E3%83%AD3%E3%83%B6%E6%9C%88%E5%88%86-10-0mg, https://koyomi-clinic.com/products/%E3%83%9E%E3%83%B3%E3%82%B8%E3%83%A3%E3%83%AD-3%E3%83%B6%E6%9C%88%E5%88%86-12-5mg, https://koyomi-clinic.com/products/%E3%83%9E%E3%83%B3%E3%82%B8%E3%83%A3%E3%83%AD-75mg, https://koyomi-clinic.com/products/%E3%83%9E%E3%83%B3%E3%82%B8%E3%83%A3%E3%83%AD-100mg, https://koyomi-clinic.com/products/%E3%83%9E%E3%83%B3%E3%82%B8%E3%83%A3%E3%83%AD-125mg
- 처리 제안: 단일 용량 공식가는 게시 단위(3개월 12펜 / 1개월 4펜)를 표기해 반영 검토. 혼합 C ¥143,000은 derived_component_sum(산술 계산값)으로만 유지하고 공식 혼합 패키지 가격으로 표기 금지. 공식 12.5mg 단일 용량 3개월 게시가 ¥151,500은 별도 항목으로 표기. 해외 단기 방문객 12펜·3개월 시나리오에는 적용 불가(최대 1개월·4펜) — 적격성 확인 전까지 완전한 여행객 총비용 후보 아님.

## UNC-03 — こよみ 클리닉 해외 도항 환자 처방 최대 1개월(4펜) 제한 ↔ 3개월 12펜 시나리오(A/B/C) — A/B/C 모두 visitorEligibilityStatus=ineligible
- clinicId: `koyomi_clinic` · type: `policy_scope_conflict`
- 2026-12-25 공지(「海外から渡航して受診される患者さまへ：処方期間についてのお知らせ」): 해외에서 도항해 진료받는 환자에게는 처방을 일률 최대 1개월분(4펜)까지로 제한. 예외: 정기 통원이 가능한 자, 일본에 장기간 체재 중인 자, 일본 국내에 거주하는 자(의사가 안전하게 추적 관찰 가능한 범위에서 처방 일수 판단). 단기 해외 방문객의 A/B/C(3개월·12펜) 시나리오에는 게시 3개월 가격(7.5mg ¥79,500·10mg ¥121,500, 혼합 C 산술 ¥143,000)을 실제 처방 가능 가격으로 적용하지 않으며, visitorEligibilityStatus=ineligible로 분리 기록했다. 예외 해당 여부는 확인되지 않아 임의로 가정하지 않는다. 공식 게시 가격은 가격 관찰 자료로 그대로 보존한다. 공식 1개월(4펜) 게시가는 7.5mg ¥27,000·10mg ¥41,000·12.5mg ¥51,000.
- 출처: https://koyomi-clinic.com/blogs/news/overseas-patients-prescription-period-202612, https://koyomi-clinic.com/
- 처리 제안: 해외 단기 방문객은 최대 1개월(4펜) 기준으로 별도 산정(공식 1개월 게시가 7.5mg ¥27,000·10mg ¥41,000·12.5mg ¥51,000). 12펜·3개월 시나리오 A/B/C는 방문객 후보에서 제외(visitorEligibilityStatus=ineligible). 예외(정기 통원·장기 체재·일본 거주) 해당 여부는 확인 후 판단.

## UNC-04 — 카부쿠리 C(혼합) 금액: 기존 141,840(=10mg 4본 42,280 + 12.5mg 4본 49,780×2) vs 공식 8본 가격 사용 시 133,960(42,280+91,680)
- clinicId: `online_kabukuri` · type: `derived_component_conflict`
- 공식 가격표에 12.5mg 8본 91,680엔이 게시돼 있어 이를 쓰면 133,960엔. 기존 계산은 4본가 두 번(49,780×2)을 더함.
- 출처: https://kabukuri.jp/pricing
- 처리 제안: 공식 8본 가격을 쓰는 133,960으로 교체 검토

## UNC-05 — 기타카미 C 금액: 기존 169,400(12.5mg 1개월 59,800×2 + 49,800) vs 공식 2개월 8본 117,600 사용 시 167,400
- clinicId: `iwate_kitakami_ekimae` · type: `derived_component_conflict`
- 공식 페이지에 12.5mg 2개월(8본) 117,600엔 게시. 10mg 1개월 49,800 + 117,600 = 167,400엔.
- 출처: https://kitakami-naika.com/medical-diet/
- 처리 제안: 167,400으로 교체 검토

## UNC-06 — 도쿄핏 C 금액: 기존 143,400(=12.5mg 3개월 가격) vs 혼합 C(10mg 1개월 42,800 + 12.5mg 1개월 47,800×2) = 138,400
- clinicId: `muse_tokyofit` · type: `derived_component_conflict`
- 기존 C 값 143,400은 12.5mg 12펜 3개월 가격과 같아 시나리오 C 정의(10mg 1개월 + 12.5mg 2개월)와 불일치.
- 출처: https://tokyofitclinic.com/
- 처리 제안: 138,400(derived)으로 교체 검토

## UNC-07 — 멀벨 C 금액: 기존 208,560(=12.5mg 12본 가격) vs 혼합 C = 10mg 4본 51,920 + 12.5mg 8본 142,560 = 194,480
- clinicId: `muse_mulbell` · type: `derived_component_conflict`
- 기존 C 값이 12.5mg 단일 12본 가격과 같음.
- 출처: https://mulbell.online/campaigns/mounjaro-new-price/
- 처리 제안: 194,480(derived)으로 교체 검토

## UNC-08 — DMM 온라인 A/B: 기존 91,450/116,050 vs 공식 4펜 단회 29,800/38,500 × 3 = 89,400/115,500(산술 참고값 derived_4pen_x3) — 공식 12펜 패키지·신규 구매 가능 가격 아님
- clinicId: `dmm_online` · type: `value_conflict`
- 공식 가격 페이지: 7.5mg 4본 ¥29,800, 10mg 4본 ¥38,500, 12.5mg 4본 ¥46,800(전부 세금·배송 포함, 単回料金 4本). 공식 문구: 「マンジャロの新規お申し込みは単回（4本）のみでの受付となります（定期便・まとめ買いの新規受付は現在行っておりません）」. 따라서 ¥89,400/¥115,500은 공식 4펜 단회 가격을 3배한 산술 참고자료(derived_4pen_x3)이며, 공식 12펜 패키지 가격이나 실제 신규 구매 가능 가격이 아니다. 4펜 단회 구매가 3회 가능하다고 가정하지 않는다. 12펜·3개월 처방의 실제 제공 가능성은 unconfirmed(twelvePenAvailabilityStatus)로 둔다. 비거주 해외 방문객 처방 적격성도 unconfirmed(visitorEligibilityStatus)로 분리하며, 일본 국내 체류 요건·일본 거주 요건과 혼동하지 않는다. 혼합 C는 실제 구성별 근거(공식 12펜·혼합 구성 게시가)가 없어 약값 미확인(null)으로 두고, 4펜 가격 기준 산술 참고값 ¥132,100(10mg 4본 38,500 + 12.5mg 4본 46,800×2)만 참고로 남긴다.
- 출처: https://www.m-onlineclinic.com/pricing
- 처리 제안: A/B 산술값은 derived_4pen_x3 참고자료로만 유지하고 공식 12펜 가격·실제 구매 가능 가격·complete로 승격 금지. 신규 신청은 단회 4펜만 접수됨을 표시. 12펜·3개월 제공 가능성과 비거주 해외 방문객 적격성은 unconfirmed 유지. C는 미확인 유지.

## UNC-09 — 미라이 메디컬 A: 기존 94,950 vs 공식 원내처방 1본 7,500×12 = 90,000
- clinicId: `mirai_medical_hakata` · type: `value_conflict`
- 공식 /price_list: 7.5mg 1본 7,500엔·10mg 1본 9,500엔·12.5mg 1본 11,500엔(원내처방). 12본 세트 게시는 없음.
- 출처: https://miraimedical.com/price_list
- 처리 제안: 90,000(derived 1본×12)으로 검토; 기존 94,950의 근거 확인 필요

## UNC-10 — 중복 의심 provider: muse_terase_nagoya(테라세 나야바시) ↔ aichi_terrace_nayabashi(테라세 나야바시)
- clinicId: `muse_terase_nagoya` · type: `alias_duplicate`
- 두 clinicId가 같은 클리닉(テラッセ納屋橋ファミリークリニック)을 가리키는 것으로 보임. 테라세 공식 페이지(diet-glp) 4본 7.5mg 40,000/10mg 50,000/12.5mg 60,000. 기존 aichi_terrace_nayabashi는 블로그(2026-01) 출처로 1개월 40,000/50,000/60,000, C 170,000.
- 출처: https://tnf-clinic.com/diet-glp/
- 처리 제안: canonical provider 병합 검토(중복 집계 방지)

## UNC-11 — 교토 긴자 미용클리닉 진찰료: 기존 F1 fee.consultation=0(pickle_record) vs 공식 기본 진찰료 初診 3,300엔/再診 2,200엔
- clinicId: `kyoto_ginza_biyo` · type: `value_conflict`
- 공식 요금 페이지 상단 '基本診察料金 初診料 ¥3,300 再診料 ¥2,200'. 단, 마운자로 연간 정기 특전은 '진찰료 무료'.
- 출처: https://kyoto-sclinic.com/price-page/
- 처리 제안: 비정기 초진 3,300엔으로 수정하고 정기 시 무료 조건 병기

## UNC-12 — 카부쿠리 방문객 자격: 2026-12-12 해외 비거주자 처방 불가 공지 ↔ 2026-12-24 처방 재개 공지
- clinicId: `online_kabukuri` · type: `visitor_policy_unverified`
- 재개 공지는 마운자로 처방 재개만 알리고 해외 비거주자 자격은 다시 언급하지 않음. 이번 공식 페이지에서 확인 불가 → 미확인.
- 출처: https://kabukuri.jp/pricing
- 처리 제안: visitor.nonResidentPrescription 미확인 유지, 추가 공지 확인

## UNC-13 — 그날 클리닉: 공식 홈·/price/에서 마운자로 가격표 미노출 → A/B/C 약값 미확인
- clinicId: `geunal_clinic` · type: `unverified_price`
- 기존 A=82,800/B=106,800은 출처 geunal.jp. 이번에 홈과 /price/를 받았으나 정적 HTML에 마운자로 절이 없음(동적 로딩/별도 페이지 추정).
- 출처: https://geunal.jp/, https://geunal.jp/price/
- 처리 제안: 미확인 유지. 동적 페이지 브라우저 조회 또는 가격 경로 확인 필요

## UNC-14 — UB클리닉 온라인 진찰료 불명확 — 공식 PDF에 진찰료 항목 없음(사무수수료 3,300/5,500엔 별도)
- clinicId: `ub_clinic_online` · type: `unverified_fee`
- PDF 가격표에는 약제비만 있고 진찰료 항목이 없음. 사무수수료: 일본 거주 3,300엔·해외 거주 5,500엔(2026-12-07 0시 이후 결제분). 배송비 착불 1,215엔.
- 출처: https://ubclinic-online.netlify.app/assets/pdf/price_list_ja.pdf
- 처리 제안: fee.consultation 미확인 유지, 사무수수료를 별도 수수료로 기록

## UNC-15 — 大美会 3개 지점 공통 페이지: 7.5mg 이상은 オンライン 가격만 게시(来院 가격 없음)
- clinicId: `hyogo_oomikai_kobe` · type: `scope_conflict`
- 2.5mg·5mg만 来院/オンライン 양쪽 가격, 7.5mg 이상은 オンライン 열만. 지점(고베·교토·오카야마) 대면 방문 가격은 미확인. 페이지의 1주일~3개월 범위 요약(7.5mg 15,000~126,000)은 실제 표(1개월 54,000·3개월 153,000)와 불일치.
- 출처: https://osaka-bc.com/price/1941/, https://osaka-bc.com/menu/mounjaro/
- 처리 제안: 온라인 경로 가격으로만 사용. 来院 가격·요약 문구 불일치는 미확인/충돌로 보존

## UNC-16 — 슬림클리닉 지점(나고야·오사카) 가격 동일 여부 — 본원 공통 월 RATE만 게시
- clinicId: `slim_clinic` · type: `branch_scope`
- F1 공통 15개 중 slim_nagoya(B,C)·slim_osaka(B,C)는 Muse 지점별 clinicId. Pickle은 slim_clinic 단일 ID로 같은 RATE(월 32,400/37,200/51,700)를 기록. 지점별 개별 가격표는 확인되지 않음.
- 출처: https://kr.slim-clinic.beauty/
- 처리 제안: 지점별 동일가 가정임을 명시, branchId 정규화 필요

## UNC-17 — 베르베레·다키모토·테라세·오키나와 등은 4본/1본/1박스 단가만 게시 → 12펜 가격은 산술 환산(derived)
- clinicId: `muse_velvaere_nagoya` · type: `derived_only`
- 공식 12펜 패키지가 없는 병원은 derived_4pen_x3 / derived_1pen_x12 / derived_box_x6로만 기록. official 패키지로 승격 금지.
- 출처: https://velvaere-clinic.com/, https://takimoto-cl.com/menu/%E7%BE%8E%E5%AE%B9%E5%86%85%E7%A7%91/, https://tnf-clinic.com/diet-glp/, https://okinawa-skincare.com/price/
- 처리 제안: derived 유지, complete 금지

## UNC-18 — F4 20건 전부 checkoutPrice 미확인(공개 페이지에 결제 전 화면 미노출, 로그인·예약·결제 금지)
- clinicId: `None` · type: `checkout_unobserved`
- 병원 약값·수수료는 공개 가격표만 확인 가능. 결제 전 최종 합계 화면은 예약/결제 진행이 필요해 확인하지 않음 → checkoutPrice=null, finalPrice=null, actualExpense=null.
- 출처: (없음)
- 처리 제안: 미확인 유지. checkoutPrice를 추정하거나 생성하지 않음

## UNC-19 — 도쿄핏(tokyofit)과 스킨랩 클리닉 도쿄(skinlab_tokyo)의 관계 — 도쿄핏 페이지는 '고탄다 클리닉(스킨랩 클리닉 고탄다)'을 진료 병원으로 표기
- clinicId: `muse_tokyofit` · type: `alias_possible`
- tokyofitclinic.com은 '도쿄핏 클리닉×TOKYOFIT', 진료 병원 '고탄다 클리닉(스킨랩 클리닉 고탄다)'. skinlab_tokyo(pickle, 스킨랩 클리닉 도쿄)와 같은 사업자/지점인지 불명.
- 출처: https://tokyofitclinic.com/
- 처리 제안: provider alias 관계 확인 필요(중복 집계 방지)

## UNC-20 — 12.5mg 가격 미게시 병원 다수 → C 시나리오 미확인 유지
- clinicId: `None` · type: `missing_12_5mg`
- lpc_tenjin, marugoto(12.5 12본 없음·단 8본 있음), ecru, niigata_shimura_skin, 대미카이 3곳, no_name_beauty, kireipas(8본 없음) 등은 12.5mg 또는 필요한 단위 가격이 없어 C를 미확인 유지.
- 출처: (없음)
- 처리 제안: 산술로 채우지 않고 미확인 유지(가능한 병원만 derived_component_sum)
