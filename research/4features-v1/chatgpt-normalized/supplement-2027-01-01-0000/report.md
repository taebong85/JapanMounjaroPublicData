# GPT 독립 조사팀 — 2027-01-01 00:00 KST 정기조사 결과

## 제출 및 정규화 출처
- Survey ID: `2026-12-31-night` (야간 회차)
- Automation ID: `6b2dc17008c88191a4013fab16e05f70`
- Completed run: `e365b82c-1bd0-8325-9ff5-dacf10be3c51`
- Scheduled: 2026-12-31 23:59 KST; started 2027-01-01 00:00:47 KST; completed 2027-01-01 00:01:54 KST.
- The completed automation returned a full report body but did not create normalized JSON, branch or PR. This coordinator supplement normalizes that recovered report; no source commit SHA is invented.

## Official Ikegawa Clinic price observations

| Dose | Official monthly four-dose price | Requested scenario arithmetic |
|---|---:|---:|
| 7.5mg | ¥37,500 | A: ¥112,500 (×3 months) |
| 10mg | ¥42,000 | B: ¥126,000 (×3 months) |
| 12.5mg | ¥55,000 | C: ¥152,000 (10mg ×1 + 12.5mg ×2) |

The published unit is a monthly four-dose set. A/B/C requested 12-dose figures are arithmetic derivations, not official three-month or mixed-dose package prices. Actual dose and quantity remain subject to physician approval.

## Consultation, reservation and delivery
- First English consultation: ¥5,500.
- English follow-up within three calendar months: ¥2,200; after three months: ¥5,500.
- Domestic cool delivery: ¥1,000–¥2,500 depending on destination.
- Online booking fee: ¥1,000, credited against the final bill; do not count it twice as an incremental expense.
- Optional English medical certificate: ¥3,300; excluded from the mandatory baseline.
- Hotel delivery requires the hotel's prior agreement to receive and refrigerate the parcel. Medicine shipment is domestic within Japan only.

## Foreign visitor conditions
The clinic's published policy says temporary international visitors staying in Japan may request an online consultation. The consultation can be joined from overseas, but medicine fulfillment is limited to a Japanese address. Up to three months may be considered only if the physician assesses the patient as stable and able to promptly access medical care if needed. The physician decides actual dose/quantity and may decline; a 12-dose prescription is not guaranteed. First-visit identity/passport documentation is required. No passport image or private identity data is included in this supplement.

## F1–F4 judgement
- F1: one official single-source clinic-policy observation; no same-key cross-team consensus asserted.
- F2: A/B/C all partial. Travel, airport/port access, Japan local travel, lodging, final shipping amount and any scenario-specific mandatory costs are incomplete; totalAmount remains null.
- F3: all three scenarios pending. No February 15–March 3 appointment, doctor approval, stock hold, confirmed itinerary or hotel cold-chain handoff verified; actuallyBookable remains unverified.
- F4: advertised monthly prices and derived arithmetic recorded separately; checkoutPrice, finalPrice and actualExpense all null.

## Official sources
- https://ikegawa-clinic.com/en/price/
- https://www.ikegawa-clinic.com/en/flow/
- https://ikegawa-clinic.com/2026-10-12/
- https://ikegawa-clinic.com/en/online/

## Privacy and adoption boundary
No passport image, contact detail, booking identifier, invoice, payment record, medical record, API key or token is included. These are GPT-owned research supplements only. Do not overwrite Pickle/Muse namespaces or promote partial amounts into canonical clinic totals or lowest-cost rankings.
