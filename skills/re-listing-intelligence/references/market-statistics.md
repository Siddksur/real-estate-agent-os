# Statistics
Use identical geography/type/status/time definition, completeness and as-of date. Keep denominators and sample size visible. Use scripts/market_stats.py for normalized sold/active/new data. Code does not query the MLS. Verify coverage flags before enabling inventory metrics; partial search counts descriptive only. No missing number treated as zero.

- Median, mean and range of valid sold prices; median less sensitive to extreme sales. Report count.
- PPSF = sold price / verified exact interior area, no terrace or assumed midpoint; if size range only, show interval or omit.
- Final and original sale/list ratios = sold / corresponding asking price ×100, mean/median of individual ratios; do not mix.
- DOM and CDOM as provider labels; separate observed calendar exposure; document relist gaps. Median/mean valid DOM.
- MOI = as-of active unique comparable properties / average monthly sold transactions. Define months of observation (e.g. 3 complete months); no sales = undefined, not zero. Scope and completeness consistent.
- SNLR = sales / new listings same period ×100; denominator explicit unique listings versus properties; zero denominator undefined. Script uses unique listing IDs in same period.
- Change % = (current - previous)/previous ×100.
- Compare equivalent periods and property mixes; distinguish seasonal and revised official stats. Do not assume changes in broad average equal individual appreciation.
- Observe sales volume, new/active inventory, absorption, exposure, reductions and relists. Explain sample limitations and market context without rigid market labels unless meaningful thresholds sourced/defined.
- Verify every statistic and macro claim against the primary publisher before use (the official {{mls_board_name}} market reports for board figures; the central bank's own site for rate decisions). Cite report, period, geography and property class. Prefer verified monthly historical index series for time adjustments; a prorated annual change is an approximate scenario only (valuation.md). Treat secondary reports of statistics or rate decisions as unverified until the primary source confirms.
- Expired/terminated listings count as exposure evidence in market metrics, not as proof a price could not be achieved.
