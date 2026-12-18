# McCoy's Store Pickup Swap Plan — 2027

`index.html` — every store keeps a pickup. Thirteen low-usage stores trade their low-mileage pickups with locations whose high-mileage trucks were due for replacement in 2027 (two at Millworks, Cleburne, Gainesville, Stephenville, Terrell, Abilene, Taylor, San Marcos, Region 1, Region 2, Region 6, Pharr Central Delivery). The newer trucks go where the miles are; the high-mileage trucks finish their life at quiet stores, deferring 2027 pickup CAPEX one year.

- **CAPEX deferred:** 13 swaps + Pharr Central Delivery spare 599029 covering 599007 (retired) = 14 × $55,000 = $770,000.
- **Pairing:** balanced assignment of transfer distance (store ZIP codes) and mileage fit (low-odometer trucks to busy locations, high-odometer trucks to quiet stores).
- Truck 599002 (Region 4) stays with Fleet. Pairs re-optimized 12/18/26 across 13 × 13.

`scripts/` builds the page (`swap_build.py` → `swap.json`, `build_swap.py`). The earlier removal-based proposal scripts remain for reference; git history has the earlier page.
