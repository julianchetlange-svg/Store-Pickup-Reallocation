# McCoy's Store Pickup Swap Plan — 2027

`index.html` — every store keeps a pickup. Thirteen low-usage stores trade their low-mileage pickups with locations whose high-mileage trucks were due for replacement in 2027 (three at Millworks, Cleburne, Gainesville, Stephenville, Terrell, Abilene, Taylor, San Marcos, Region 1, Region 6, Pharr Central Delivery). The newer trucks go where the miles are; the high-mileage trucks finish their life at quiet stores, deferring 2027 pickup CAPEX one year.

- **CAPEX deferred:** 13 × $55,000 = $715,000.
- **Pairing:** balanced assignment of transfer distance (store ZIP codes) and mileage fit (low-odometer trucks to busy locations, high-odometer trucks to quiet stores).
- Truck 599002 (Region 4) stays with Fleet; Victoria is paired with Pharr Central Delivery (599031).

`scripts/` builds the page (`swap_build.py` → `swap.json`, `build_swap.py`). The earlier removal-based proposal scripts remain for reference; git history has the earlier page.
