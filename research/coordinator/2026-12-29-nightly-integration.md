# 총괄 통합 기록 — 2026-12-29 야간 회차

- 회차키: `2026-12-29-nightly`
- 통합 기준 main: `2f86daf275c9d280d5b509223ff19a15812e1f76`
- 총괄 브랜치: `coordinator/nightly-2026-12-29-integration`
- 기록 시각: 2026-12-30 10:21 KST

## 1. 제출물 확정

### Pickle — 20:00 정기조사
- 원본 PR: [#54](https://github.com/taebong85/JapanMounjaroPublicData/pull/54)
- 브랜치: `pickle/scheduled-2026-12-29-2000`
- 제출 commit: `a55331e72a71d0fa05fab4b4912ee144032410f1`
- 조사 확인시각: 2026-12-29 20:35 KST
- GitHub commit 생성시각: 2026-12-29 20:19:27Z (20:19:27 KST)
- 원본 PR base `e3be136...`는 현재 main과 달라 직접 병합하지 않음. 최신 main 위에 데이터 파일을 재적용.

재적용 파일 10개:
1. `data/clinics/part-01.json`
2. `data/clinics/part-02.json`
3. `data/clinics/part-03.json`
4. `data/freshness-summary/part-01.json`
5. `data/pickle-history/changeEvents/part-01.json`
6. `data/pickle-history/researchHistory/part-01.json`
7. `data/routes/part-01.json`
8. `data/transport-deals/part-01.json`
9. `data/travel-prep/part-01.json`
10. `data/travel-scenarios/part-01.json`

검증: JSON parse 10/10 PASS, 원본 manifest 기준 UTF-8 bytes·recordCount·SHA-256 10/10 PASS, 각 파일 1MiB 미만. Pickle canonical data는 최신 main에서 이 경로들에 이후 변경이 없음을 확인하고 재적용함.

조사 판단:
- 병원 11곳 재확인, A/B/C 약값 및 외국인 정책의 가격 변경은 보고되지 않음.
- Slim 처방 증명서 정책은 optional로 해소. 기본 최저가 총액에 증명서 비용을 강제하지 않음.
- 항공 11건 가격 관측 갱신은 예약목록 관측. 최종 checkout/결제 가격으로 승격하지 않음.
- 3/2→3/3 오사카 호텔 ₩110,302는 검색목록 관측. 객실 냉장고 표기만으로 의약품 보관 적합성을 확정하지 않음.
- 재고는 X 재조회가 없어 과거 값 유지.
- 총비용 완성 병원 0곳, 일부 비용 미확인 116곳, 병원 약값 미확인 102곳 유지.

### Muse — 21:30 정기조사
- 제출 commit: `154391203c2b4bb977e51ae64d0ad05bcea86f70`
- checkedAt: 2026-12-29 21:29 KST
- commit 생성시각: 2026-12-29 21:38:21Z (21:38:21 KST)
- 해당 commit은 기준 main의 조상으로 이미 반영되어 있음. 중복 append 및 파일 재복사 금지.
- 최신 main에는 추가로 2026-12-30 09:30 Muse commit `2f86daf275c9d280d5b509223ff19a15812e1f76`도 포함됨.
- 현재 Muse 누적 이력: researchHistory 417, priceHistory 413, sourceHistory 31, changeEvents 36.

### GPT — 23:58 PMDA 안전성 보완
- 원본 PR: [#60](https://github.com/taebong85/JapanMounjaroPublicData/pull/60)
- 브랜치: `chatgpt/4features-v1.2-supplement-20261229a`
- 제출 commit: `f3504e225279a96566cda2c464a1ff3cb3876521`
- checkedAt: 2026-12-29 23:58:24 KST
- PR 제출시각: 2026-12-30 00:00:11 KST
- 원본 GPT namespace 경로에 4개 JSON과 1개 보고서, 별도 manifest를 보존.

검증: JSON parse 4/4 PASS, payload 5개 파일의 UTF-8 bytes·SHA-256 5/5 PASS, 모든 파일 1MiB 미만. GPT 제출 보고서의 프라이버시 항목은 수동 검토 결과 개인/결제 식별정보 없음. CI는 이 원본 PR에서 실행되지 않았다고 보고되어 PASS로 간주하지 않음.

공식 PMDA 2026-12-23 문서의 tirzepatide 포함 GIP/GLP-1 작용제 안전성 개정사항을 안전성/출처 자료로만 보존. NAION과 약물의 인과관계는 PMDA가 확립되지 않았다고 별도 표기. 이 자료만으로 병원 자격·처방량·가격·재고·예약·여행 가능성을 변경하지 않음.
- 공식 문서: https://www.pmda.go.jp/files/000284084.pdf

## 2. manifest 재조정

- data manifest split fileCount: 58
- data manifest totalBytes: 18,410,891
- maxFileBytes: 1,045,702 (`data/clinics/part-02.json`, 1MiB 제한 미만)
- 병원: 218
- 경로: 73
- Pickle 누적 이력: research 431 / price 156 / source 325 / changeEvents 237
- Muse 누적 이력: research 417 / price 413 / source 31 / changeEvents 36
- GPT 기존 원본 이력: clinicVerifications 63 / price 38 / research 41 / source 68 / changeEvents 15 / featureSupportSnapshots 6

세 팀의 원본 namespace는 분리 유지. 기존 77개 F2 비용 구성요소의 채택 결과를 되돌리거나 중복 반영하지 않음. GPT 안전성 보완은 별도 read-only research 경로로 보존하며 canonical F1-F4 record totals는 변경하지 않음.

## 3. 회차·대기열 경계
- 이번 회차: 2026-12-29 야간, Pickle 20:00 + Muse 21:30 + GPT 23:58 supplement.
- Pickle 2026-12-30 08:00 PR #61 (commit `c51d871f193de0a96d589416f0820b290e99190c`)은 이번 회차에서 제외하고 별도 pendingSubmission으로 기록.
- 스크린샷의 “GPT-6 파일 12개 순차 생성”은 기존 GPT 6개 파일 묶음 2개와 일치함: PR #47의 `supplement-2026-12-29a` 6개 파일(merge commit `73c39e2`) 및 PR #51의 `supplement-2026-12-29b` 6개 파일(merge commit `d56ee6d`). 두 PR 모두 이미 main에 병합되어 있으므로 재복사하지 않고 기존 main 자료로 확인함. 이번 야간 회차의 신규 GPT 제출물은 별도 PR #60의 payload 5개와 manifest 1개임.

## 4. 진행상태
- 데이터 재적용 및 원본 해시 검증: PASS
- JSON/manifest 재조정: 완료
- 총괄 PR: [#62](https://github.com/taebong85/JapanMounjaroPublicData/pull/62) OPEN / mergeable 확인됨
- 총괄 통합 PR: [#65](https://github.com/taebong85/JapanMounjaroPublicData/pull/65) MERGED — `b66946a0d91e9d2eb807be23b1f4620511e0e203`
- PR CI: [Run #52662369525](https://github.com/taebong85/JapanMounjaroPublicData/actions/runs/52662369525) SUCCESS
- PublicData main CI: [Run #52662438470](https://github.com/taebong85/JapanMounjaroPublicData/actions/runs/52662438470) SUCCESS
- Pickle 20:00 및 GPT 23:58 제출 상태: 통합 완료로 전환. Muse 21:30는 기존 main ancestor로 중복 반영하지 않고 통합 이력 보존.
- App main: `39274cdb3179ed92c6e05baf31913337c38436b5`
- App PR CI #52662812191: SUCCESS — 최신 PublicData main `d3175ea7d2ff74eb5cbd339f627672700ad515d2` checkout, 분할데이터 및 앱 회귀검사 PASS
- App main CI #52663032238: SUCCESS — Android build, APK signature/package verification, artifact upload, Release publish PASS
- APK: `app-debug.apk`, 67,077,734 bytes, SHA-256 `b6d62cc993006b3a7db5ab81514adc7509621c0cb02f9b2017682b1ffb028e49`
- Release: [android-apk-latest](https://github.com/taebong85/JapanMounjaroApp/releases/tag/android-apk-latest)
- 실기기 설치·화면 검증: BLOCKED (사용자 확인 필요)

PR #65와 main CI가 성공했으므로 Pickle 20:00 및 GPT 23:58을 integrated로 기록. 앱 동기화·앱 CI·APK·실기기 검증은 별도 후속 단계이며 아직 완료되지 않음.
