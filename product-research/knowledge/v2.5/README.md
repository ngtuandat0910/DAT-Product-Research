# DAT PDF Extraction & SKU Database V2.5

Plugin: https://chatgpt.com/plugins/plugins_6afc4de1d7888191ad13509b9f170ddd (2.5.0). Local module: skills/dat-pdf-sku.

This public directory records the interface and workflow only. Do not upload source PDF files, full extracted text/tables, a private SQLite database, reviewer details, or unauthorized data.

- Discovery artifacts from GitHub Actions are link candidates, not PDF evidence.
- Obtain authorized PDFs; compute SHA-256 and extract physical page numbers, page labels, text, table rows and bounding boxes locally.
- Candidate batch: document metadata plus candidates. A fact needs exact SKU and literal value in a contiguous evidence excerpt or table row from the physical page. Human review of header, unit, applicability and footnotes is mandatory. No OCR-based automatic approval.
- SQLite stores source hashes and exact SKU identity keys (manufacturer/category/series/SKU/revision_context/region/duty/voltage_class/frame/field_id/unit/condition). Duplicate facts are idempotent; conflicts are surfaced. Review is a named attestation, not replacement approval.
- Public catalog V2.3 remains unchanged. Transfer only explicitly authorized and checked facts using its existing schema, review and current SHA guard. Do not push the local DB.
- The V2.2 report validation and logo gates remain mandatory. No claim of complete series coverage from local DB counts.

Release status: 16 synthetic unit tests passed locally. No actual INVT PDF or real SKU fact ingested in this release. Online workflow artifact not yet verified.
