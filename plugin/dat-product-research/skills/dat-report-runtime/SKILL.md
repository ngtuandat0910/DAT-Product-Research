---
name: dat-report-runtime
description: "Thực thi báo cáo DAT PDF/Excel bằng runtime V2.6 có khóa tài nguyên, cổng V2.2, log, preview và nghiệm thu trực quan."
---

**V4.0:** Follow [Unified Execution Policy](../dat-product-research/references/execution-policy-v4.md) for all execution paths. No MCP or Python prerequisite for research. Technical gates remain mandatory; disregard legacy routing instructions.

# Report Runtime 2.6.2
Read runtime-guide.md and runtime-lock.json in references. Native: verify pinned runtime 3.1.1, run dat_runtime.py diagnose or preflight --package <verified-root>; prepare --package <verified-root> --data <actual-report.json> --out <new-directory> [--excel]. Inspect actual engine-log.json, run-manifest.json, PDF and all pages. Run attest --out <directory> --reviewer <actual-role> --note <actual-observations> --confirm-visual only after real inspection. Never bypass V2.2 via dat_engine.py. Remote optional, public inputs only, preflight and required auth. dat_report_preview yields DRAFT. If inaccessible, produce labeled DRAFT using available artifact tools or chat + JSON. No claim of canonical execution. Preserve 20 sections, numerical dimensions and technical gates; drawings optional. Use approved logo bytes only.
