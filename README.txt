Local server preview 4.7.3. All planet and ascendant queries use Swiss Ephemeris API, not interpolation. Python server required; not GitHub Pages compatible. Gregorian astronomical years -002999 through 3000; historical offsets manual. Browser and independent accuracy tests pending. Run pip install -r requirements.txt; python server.py; open http://127.0.0.1:8765/.
Run python test_api.py for 195 sample chart requests and invalid input checks.

V4.7.6: direct Julian Day API; UTC boundary tests; run python -m unittest test_api test_boundaries.

V4.7.7: HTTP integration regression tests: python -m unittest test_api test_boundaries test_http

V4.7.8: run python test_combined.py (Node.js required). API-derived Moon values tested against extracted app dasha functions; chart range checks only.

V4.7.9: Added reference-table varga regression test and invalid-input guard. Not independently ephemeris-validated.

V4.7.10: ICS UTF-8 line folding, text escaping, reminder validation and exact period boundary traversal. Calendar helper tests only; device import not tested.

V4.7.11: Countdown formatting guards non-finite values; 12 unit cases. Browser integration not tested.

Deployment candidate: Dockerfile included. Set HOST=0.0.0.0 and PORT to hosting provider port. HTTPS must be provided by host. Online-only calculations. Swiss Ephemeris licensing must be reviewed before public deployment. Not a verified final release.

Deployment: render.yaml defines a Docker web service with /healthz. Hosting account and deployment approval required. Free hosting may sleep. Verify Swiss Ephemeris licensing before public deployment.
