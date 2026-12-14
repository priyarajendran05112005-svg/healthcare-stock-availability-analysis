# Diabetes Care and Pharmacy Stock Availability Analysis

## Operational question
Which clinic should receive a 90-day antidiabetic inventory reliability pilot? Compare January–October 2026 across six clinics.

## Evidence
Vidyanagar records 33 stockout product-days across 50 product-months, followed by Nashik Road (26) and Rajarampuri (23). Vidyanagar has 61 diabetes patients, 55 tested and 23 with latest HbA1c at least 8% (41.82%). Dharwad has 51 diabetes-indication safety reports, including 6 serious reports. These are contextual counts, not incidence.

## Recommendation
Prioritise Vidyanagar for weekly stock review, supplier lead-time checks and coordination between the clinic manager and pharmacy lead. Start within 30 days of approval. This is an operational hypothesis, not medical advice.

## Success measures
Proposed 90-day targets: reduce stockout product-days from 3.3 per month to at most 1.65 per month; increase testing coverage from 55/61 (90.16%) to at least 95%; review elevated HbA1c share with denominators, without assuming an inventory effect.

## Methods and quality
Use latest nonmissing diabetes HbA1c per patient per clinic; aggregate pharmacy product-months and join through site_map. Aggregate safety reports separately by district. Validate unique keys, mapped sites and numeric ranges. Missing HbA1c is not imputed.

## Privacy and limitations
Synthetic records only; publish aggregates, not patient keys. Testing selection, repeat attendance, case mix and reporting bias limit comparisons. Stockout product-days can overlap and do not quantify lost sales or patient access. Safety reports lack exposure denominators. No causal or patient-level linkage is established.

## Leadership ask
Approve one inventory pilot, assign the pharmacy lead and clinic manager, and review measures at day 90 before expansion.