PROJECT 1 - COMPLETE E-COMMERCE ETL + EDA PROJECT
=================================================
This is a complete standalone folder. Do not merge with the older project.
Use Python 3.10 or later. Extract the ZIP and open Project-1-Complete in VS Code.
Stop any old API/dashboard processes first (Ctrl+C in their original terminals).

1. INSTALL LIBRARIES (VS Code terminal, inside this folder)
   python -m pip install -r requirements.txt
2. GENERATE CSV, SQLITE AND EDA PLOTS FROM THE LOCAL API
   python run_project.py --pipeline-only
3. RELOAD AND CHECK CSV
   python check_csv.py
   Run steps 2 and 3 again to demonstrate zero duplicate IDs.
4. DEMONSTRATE VALIDATION REJECTION
   python test_validation.py
   This adds a synthetic record in memory only. Its price=-100 and rating=7
   violate Pydantic constraints. output/rejected_demo.csv is the test evidence.
   The original products.json and normal rejected_products.csv are unchanged.
5. START BOTH SERVERS IN ONE TERMINAL
   python run_project.py
   Open http://127.0.0.1:5000 and click Run Pipeline Again.
   Keep the terminal open. Ctrl+C stops the launcher and its child servers.
   Chart.js is loaded from an internet CDN, so internet access is needed for
   the charts if the browser has not already cached it.
6. POSTMAN (while step 5 runs)
   Import Postman_Viva.postman_collection.json into Postman.
   In collection Variables, set api_key locally to ECOMMERCE_API_KEY from .env.
   Test all products (200), pagination (200), missing key (401) and invalid
   query (400). Do not export or share the populated key.
7. GITHUB
   This ZIP does not include your Git history. Use your existing repository
   and review/commit your own changes. .gitignore excludes .env and SQLite DB.
   If .env was previously tracked, remove it from tracking and rotate the key.

DATA FLOW
Original source: DummyJSON API -> export_products.py -> products.json.
Runtime: local JSON -> authenticated Flask API (5001) -> HTTP GET from ETL
-> pandas transform -> Pydantic validation -> CSV and SQLite -> EDA/dashboard
(5000). This does NOT fetch the third-party API live on each pipeline run.
The rubric does not explicitly require a third-party API; confirm with your
instructor if their interpretation requires one. Local key is not a DummyJSON key.
A fresh local-only API key is included in .env instead of the original key.
If .env is absent (e.g. after Git clone), run_project.py creates a new local key.
Do not commit .env. No third-party API credential is included or needed.

EXPECTED RESULTS FROM THE INCLUDED SNAPSHOT
194 raw records; 92 missing brands handled; 194 valid; 0 normal rejected;
11 columns; 0 duplicate IDs; 24 categories; 25 products with stock below 10.
Synthetic validation test: 194 valid, 1 deliberately rejected record.
CSV files are overwritten, not appended, and index=False prevents an extra index.

VERIFICATION
See VERIFICATION.txt for tests run in the preparation environment and limits.
