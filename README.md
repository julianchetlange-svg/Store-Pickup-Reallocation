# McCoy's Store Pickup Swap Plan — 2027

`index.html` — every store keeps a pickup. Twelve low-usage stores trade their low-mileage pickups with locations that hold the 12 pickups in the 2027 budget plan (two at Millworks, Cleburne, Gainesville, Stephenville, Terrell, Abilene, Taylor, San Marcos, Region 1, Region 6, Pharr Central Delivery). The newer trucks go where the miles are; the high-mileage trucks finish their life at quiet stores, deferring 2027 pickup CAPEX one year.

- **CAPEX deferred:** all 12 budgeted 2027 pickups × $55,000 = $660,000. Pharr Central Delivery spare 599029 also covers 599007 (retired; not budgeted). Roswell (601031) keeps its pickup.
- **Pairing:** balanced assignment of transfer distance (store ZIP codes) and mileage fit (low-odometer trucks to busy locations, high-odometer trucks to quiet stores).
- Truck 599002 (Region 4) stays with Fleet. Pairs re-optimized 12/18/26: 13 low-usage stores × 12 budgeted trucks.

`scripts/` builds the page (`swap_build.py` → `swap.json`, `build_swap.py`). The earlier removal-based proposal scripts remain for reference; git history has the earlier page.
