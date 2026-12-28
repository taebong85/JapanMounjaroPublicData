# GPT 4-feature v1.2 — 2026-12-29 independent refresh

Checked at 2026-12-29T00:03:54+09:00. Base PublicData main: efabe063b387450db84eb86bc8620aef868983d5.

## Repository and team status
- Read latest common directive from main.
- Pickle PR #34: CLOSED, not merged.
- Muse PR #38: CLOSED, not merged.
- GPT PR #37: OPEN, not mergeable at check; head 6e9f5d7c362d8ac2c72a112258563fad19756037.
- GPT PR #39: CLOSED, not merged; head bfed39b1cd866f414d4ce7423625c1f662b58623. Its six supplement-x files are present in current main tree, but PR compare is diverged (main has independent later commits; 24 main commits after the old base). Treat main as authoritative; do not reopen/merge old PR.
- PublicData main head: efabe063b387450db84eb86bc8620aef868983d5.
- PublicData manifest generated 2026-12-28T21:31:27+09:00: 218 clinics, 73 routes, 57 files, completed total-cost clinics 0. GPT history counters: clinicVerifications 63, priceHistory 38, researchHistory 40, sourceHistory 53, featureSupportClinics 4, changeEvents 15, featureSupportSnapshots 6.
- App export snapshot generated 2026-12-24T01:30:00+09:00; it is stale relative to PublicData manifest and should not be treated as current.
- Main sync JSON is a 470-byte stub; manifest/data split is authoritative.

## New direct public observations
1. MHLW minister press briefing 2026-12-08: the minister says prescriptions to foreign visitors should be limited to the amount needed during their Japan stay, and further care after return should be through their home-country physician. The briefing notes emergency transports associated with unsupervised diet use, nationwide presence of providers prescribing to visitors, and no reported impact on domestic diabetes-patient supply at that date. This is an official ministerial position and safety recommendation, not a statute, universal ban or fixed pen cap.
2. Lapis Clinic Tenjin official page: 7.5mg 4 pens ¥27,000 and 10mg 4 pens ¥33,000, tax included; overseas-resident first consultation ¥4,000, repeat consultation free. Overseas residents are not uniformly required to attend every four weeks; timing is discussed based on prescription interval. Doctor determines dose/quantity and stock may prevent requested quantity. Free cooler bag and ice packs for return trip; storage 2–8°C refrigerated, or carton protected at <=30°C and use within 21 days if refrigeration unavailable.
3. L&G Shinjuku official price table effective 2026-12-04: 7.5mg 12 weeks/12 pens ¥114,000; 10mg 12 weeks/12 pens ¥138,000, tax included. Official page warns supply instability and inability to guarantee requested dose/quantity. Consultation fee is not shown in the price table. Secondary Korean guides report tourist consultations, but official page reviewed does not confirm visitor eligibility; do not upgrade that to official evidence.

## F1-F4 summary
- F1: 5 new observations. 0 consistent cross-team matches newly established in this pass; 4 single-source official observations; 1 visitor-policy eligibility item unverified.
- F2: 6 clinic-scenario rows (2 clinics x A/B/C): complete 0, partial 4, unpriced 2. Missing mandatory transport/last-mile/fees remain null.
- F3: 6 rows: feasible 0, conditional 0, pending 6, infeasible 0. No date-specific complete itinerary/slot/stock/doctor/pickup chain.
- F4: advertised 4, checkout 0, final 0, actualExpense 0. finalPrice and actualExpense remain null.
- No final-cost ranking; 3-month supply for use after return conflicts with MHLW's stated visitor-safety position. This is not represented as a legal prohibition or blanket cap.

## Role and validation
- Only GPT namespace supplement on a new branch; no Pickle/Muse originals, canonical data, main, app, loader/UI or APK modified.
- No booking, payment, prescription or medical advice made.
- Payload JSON parsing, file sizes and SHA-256 re-download verification are pending until upload completes. CI is not claimed PASS.
