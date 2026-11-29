# INVT source discovery runner (V2.4.1)

The repository is public. Only code and authorized factual source metadata belong here. Do not commit PDFs, extracted tables, product images, DAT assets, private documents or credentials.

## Offline tests
```bash
python -m unittest discover -s crawlers/invt/tests -v
```

## Controlled online run
Verify the manufacturer's terms and obtain authorization for automated access and intended data use before enabling online discovery. See https://www.invt.com/legal-statement . The crawler does not bypass authentication, robots.txt, redirects, rate limits, or download forms. It discovers links, not complete SKU data. Unavailable robots policy fails closed; HTTP 401/403/429/503 stops the run.
```bash
python crawlers/invt/scripts/invt_crawler.py crawl --authorized --limit 20 --delay 3 --out invt-discovery.json
```
On GitHub Actions choose **DAT INVT source discovery** > Run workflow. Default mode is offline test; select authorized access only when the conditions above are met. The online run produces a short-lived JSON artifact, never updates the catalog automatically. A failed/partial run is not proof of absence.

## Ingestion review
1. Review discovered URLs, actual manufacturer/series/region, revision and document title.
2. Obtain only permitted documents through official channels. Keep originals and page extraction outside this public repository; SHA-256 the original and verify printed/PDF page number.
3. Extract locally using DAT Product Research's canonical CLI, inspect original tables and drawings, and populate the V2.3 catalog schema with source ID, locator, scope, raw value, unit and applicability.
4. Separate CANDIDATE from REVIEWED. Do not publish restricted facts, tables, PDF or images. A reviewed row is not a replacement approval. Reconcile using the current catalog blob SHA; require explicit review before committing changes.
5. Use the DAT V2.2 replacement and report gates. An inaccessible source or asset remains BLOCKED/DRAFT.

The public workflow is deliberately read-only, has no schedule, and does not mirror documents. For private manual processing use an authorized local environment or private storage with appropriate rights.
