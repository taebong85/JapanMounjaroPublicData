# GPT 4-feature v1.2 — 2026-12-29 independent refresh

Checked at 2026-12-29T00:03:54+09:00. Base PublicData main: efabe063b387450db84eb86bc8620aef868983d5.

## Repository and team status
- Read latest common directive from main.
- Latest Pickle scheduled 20:00 KST submission: PR #46 OPEN, head `12776df711aa469cc4c6f8566d1c9c8d27c80d56`. Its base is older than current main and compare is diverged (ahead 1 / behind 1); it requires rebase and coordinator review before integration. Earlier Pickle PR #34 is CLOSED, not merged.
- Muse 2026-12-28 21:30 KST regular report: SUBMITTED and already on main. Commit `efabe063b387450db84eb86bc8620aef868983d5` (message: `Muse regular research 2026-12-28 21:30 KST (rate 8.2355, no clinic price change)`) is the current PublicData main commit. It updates `data/manifest.json`, Muse changeEvents, priceHistory, researchHistory, sourceHistory, and `data/prices/muse-priceHistory/part-01.json`. Main manifest Muse counters after this commit: researchHistory 372, priceHistory 368, sourceHistory 28, clinics 36, routes 21, changeEvents 30. User-provided report confirms app research log ID 31; the GitHub commit independently confirms publication. Earlier Muse PR #38 is CLOSED/unmerged and is not the 12/28 21:30 submission.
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
- F1: 6 records. 0 consistent cross-team matches newly established in this pass; 5 single-source observations (official primary-source records); 1 visitor-policy eligibility item unverified.
- F2: 6 clinic-scenario rows (2 clinics x A/B/C): complete 0, partial 4, unpriced 2. Missing mandatory transport/last-mile/fees remain null.
- F3: 6 rows: feasible 0, conditional 0, pending 6, infeasible 0. No date-specific complete itinerary/slot/stock/doctor/pickup chain.
- F4: advertised 4, checkout 0, final 0, actualExpense 0. finalPrice and actualExpense remain null.
- No final-cost ranking; 3-month supply for use after return conflicts with MHLW's stated visitor-safety position. This is not represented as a legal prohibition or blanket cap.

## Role and validation
- Only GPT namespace supplement on a new branch; no Pickle/Muse originals, canonical data, main, app, loader/UI or APK modified.
- No booking, payment, prescription or medical advice made.
- JSON: all four payload JSON files were fetched again from the submitted GitHub branch and parsed successfully. Record counts matched their declared summaries (F1 6, F2 6 scenarios / 54 components, F3 6, F4 5).
- Payload bytes: 45,812 UTF-8 bytes total; all five payload files below 1 MiB. SHA-256 values were recalculated from GitHub-redownloaded contents using a standard implementation whose `abc` test vector matched `ba7816bf...15ad`; manifest digests are populated accordingly. No invalid or placeholder hashes are presented.
- CI: no PublicData workflow run/check was found for this PR; CI is not claimed PASS. No merge or main write performed.
