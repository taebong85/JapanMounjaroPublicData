# GPT 조사팀 — 2027-03-03 후쿠오카·나고야 귀국편 시간 후보 검증

- 확인 시각: 2026-12-28T13:18:00+09:00
- 기준 main: 7219734e21d0f8b7f8ac88c0b70a671d478f5066
- 공통 지침 blob: cf0437b4f6a78f62180db77e7bbe8b2884ecdcaf
- 목적: 공개된 귀국 시간표 후보를 기록하되, 실제 운항·좌석·기존 운임과의 동일 예약 조합을 확인하지 못한 값은 후보로만 남긴다.

## 1. 후쿠오카 FUK→ICN, 2027-03-03 (수)

| 편명 | 출발–도착 | 공개 운항 조건 | 판정 |
|---|---|---|---|
| Jeju Air 7C1402 | 08:55–10:30 | 수요일 별도 schedule line, 2026-10-28~2027-03-24 | 너무 이른 귀국 후보 |
| Jeju Air 7C1404 | 13:00–14:30 | 2027-01-05~03-27 매일 | 이른 귀국 후보, clinic compatibility 미확인 |
| Jeju Air 7C1406 | 17:50–19:30 | 2027-01-05 이후 평일 | 늦은 귀국 후보, 좌석 미확인 |
| Jeju Air 7C1408 | 18:55–20:30 | FlyTeam daily vs Flight.info weekdays | 운항 빈도 충돌 |

FlyTeam의 OAG 기반 시간표는 7C1402의 수요일 별도 편성을 08:55–10:30으로 표시한다. 7C1404는 13:00–14:30 daily, 7C1406은 Flight.info 기준 평일 17:50–19:30이다. 7C1408은 출처 간 운항 빈도가 달라 conflicting으로 보존한다. 모든 자료는 2차 시간표 DB이며 항공사 예약화면에서 좌석이나 3/3 실제 운항을 확정하지 않았다.

Pickle의 ICN→FUK 06:30–07:55 / ₩293,500은 귀국편 번호를 저장하지 않았다. 따라서 위 후보 중 무엇이 그 왕복가에 포함됐는지 알 수 없다. 가격과 시간표를 임의로 결합하지 않는다.

## 2. 나고야 NGO→ICN, 2027-03-03 (수)

TRAICY가 2026-09-06 보도한 진에어 동계 운항 추가편 공지는 2027-03-02~03-27 기간 나고야-인천을 하루 3왕복으로 증편하고, 추가 귀국편 LJ294를 18:30 NGO 출발–20:55 ICN 도착으로 제시한다. 3/3은 해당 기간에 포함된다.

Pickle의 ICN→NGO Jin Air 07:30–09:30 / ₩249,200 listing은 귀국 편명·시각이 없다. LJ294는 별도 귀국편 후보로 기록하며 ₩249,200의 동일 예약 조합이라고 단정하지 않는다.

## 3. 여행 판정에 미치는 영향

- 귀국 시간표 후보는 확보했지만, 원본 Pickle/Muse 기록의 returnTimeConfirmed 값을 true로 바꿀 근거는 아니다.
- FUK는 17:50/18:55의 늦은 귀국편 후보가 있어 clinic visit을 검토할 수는 있으나, 특정 시간의 예약 가능/좌석/동일 운임조합/진료시간이 확인되지 않았다.
- NGO는 LJ294 18:30 귀국편 후보가 있어 07:30 출발 목록과 일정상 검토 가능하나, fare pairing과 공식 좌석은 미확인.
- verdict는 feasible로 올리지 않고 pending/conditional 유지. actuallyBookable unverified, finalPrice null, complete totals 0, ranking null.

## 4. 출처

- FlyTeam 7C1402 OAG schedule: https://flyteam.jp/en/flightnumber/7C1402
- FlyTeam 7C1404 schedule: https://flyteam.jp/en/flightnumber/7C1404
- Flight.info 7C1406 schedule: https://www.flight.info/7C1406
- FlyTeam 7C1408: https://flyteam.jp/en/flightnumber/7C1408
- Flight.info 7C1408 (conflict): https://www.flight.info/7C1408
- TRAICY Jin Air Mar 2-27 additional schedule notice: https://en.traicy.com/posts/2026090639768/

## 5. 잔여 확인

1. Jeju Air official flight schedule search for FUK-ICN on 2027-03-03 and live inventory.
2. Jin Air official search for NGO-ICN on 2027-03-03 and LJ294 inventory.
3. Exact selected return flight corresponding to stored ₩293,500 FUK and ₩249,200 NGO search listing.
4. Clinic opening, appointment, prescription/stock, station-airport movement and check-in buffer.