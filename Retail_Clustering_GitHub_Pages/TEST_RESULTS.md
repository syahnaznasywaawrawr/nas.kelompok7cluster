# Verification
- Refit using Group 7 preparation export: 7,173 cities; C0 332, C1 1,477, C2 5,364; sampled silhouette 0.37075407023001017. Median risk/opportunity and sample risk scores match notebook output.
- Preprocessing parameters (feature order, log features, RobustScaler center and scale) match Cell 202 of the latest uploaded notebook.
- Node test: 7,173/7,173 JavaScript assignments match reconstructed Python model; four invalid inputs rejected.
- Chromium DOM test with local JSON injected in memory: search, state/cluster filters, city detail, simulation, empty results, pagination, CSV export, mobile viewport (390px), no JavaScript page errors.
- Actual HTTP navigation to local server was blocked by the execution environment. GitHub Pages live publishing has not been performed or tested. Relative asset paths are used for repository subpaths.
- Original model object in Colab RAM not available; reconstruction checked against stored notebook summaries, not a direct export of every original label.
