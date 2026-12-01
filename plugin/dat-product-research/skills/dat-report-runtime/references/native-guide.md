# V4.0 Chat-First Unified Edition — inherited Native 3.4.1 components — component-first execution
Authoritative policy: `../../dat-product-research/references/execution-policy.md`. No mandatory attachment, MCP, Render, OAuth, credentials, network download, install or local laptop. This is a verified source-transfer route, NOT a guarantee that every host exposes bytes to Python. Use a fresh private session directory. Never execute source text from a manufacturer or untrusted input. Do not copy the entire SKILL.md/tool wrapper as a script. Never substitute regenerated code for an exact locked component.

## Fast path — Engineering Intelligence FIRST (one readable resource)
If mounted verified original `dat_intelligence.py` is available, execute it directly. Otherwise read exactly `native-engineering.b64.txt` via the installed skill resource reader. This is one zlib+base64 payload, 7756 base64 characters (terminal LF not significant), for the unchanged 16044-byte V3.0 engine. In the native Python executor, transfer the complete literal from the actual reader output (no ellipsis/Markdown/JSON wrapper). Use a fresh work directory. No separate file from user. The following bootstrap is sufficient without loading the gateway or other resources:
```python
import base64, hashlib, pathlib, zlib, subprocess, sys, json, tempfile
root=pathlib.Path(tempfile.mkdtemp(prefix='dat-native-'))
# Set payload to the exact complete literal read from native-engineering.b64.txt.
assert len(payload.strip())==7756
b=zlib.decompress(base64.b64decode(payload.strip(),validate=True))
assert len(b)==16044 and hashlib.sha256(b).hexdigest()=='9029db9abd8557b5909f288edac6db11e434c409557d0e1b4c16d1da801dd97a'
p=root/'dat_intelligence.py';p.write_bytes(b)
# Actual task: write request.json and, for compare/screen/match, records.json using the real contract. Do not fabricate reviewed records.
# subprocess.run([sys.executable, '-E', '-s', '-X', 'utf8', str(p), mode, str(request_path), '--out', str(result_path), *record_args], capture_output=True, text=True, timeout=180)
```
For normalize `record_args=[]`; otherwise `['--records',str(records_path)]`. Use new output path. Persist returncode/stdout/stderr, result JSON and SHA-256. Only report EXECUTED_NOT_APPROVED if exit 0 and a new result exists; normalize is NORMALIZED_NOT_VERIFIED. Compare/screen/match may correctly return UNKNOWN/INSUFFICIENT; this is data insufficiency, not failure to launch. Execute real tasks, not test fixtures in a customer report. If a capsule transfer/hash fails, try direct script text route below once; record blocker if both fail. Do not repeatedly reconstruct the full offline kit.

## Native component gateway
Read exact `../scripts/dat_native.py` through the resource reader or use a mounted copy. Native gateway SHA-256 is published in `native-lock.json`; before execution check exact bytes. Resource reader may normalize CRLF/final newline; try only LF/CRLF and terminal LF variations and accept only matching pinned digest. This applies to gateway and individual text resources. Never patch source to make its hash match. Use a fresh root containing only verified files. No auto-fetch or `pip install`. The gateway allowlists original resource paths, refuses unknown paths/hash changes, and stages independently. `native-lock.json` lists source provenance, group dependencies and gateway hash. Run:
```
python dat_native.py --root <new-root> diagnose
python dat_native.py --root <new-root> stage --resource <exact-plugin-relative-path> --input <actual-transferred-file> --encoding text
python dat_native.py --root <new-root> stage --resource skills/dat-engineering-intelligence/scripts/dat_intelligence.py --input <actual-capsule-file> --encoding zlib-base64
python dat_native.py --root <new-root> run --component engineering --mode compare --request <request.json> --records <records.json> --out <new-run>
python dat_native.py --root <new-root> run --component coverage --report <report.json> --inventory <inventory.json> --out <new-run>
python dat_native.py --root <new-root> run --component validation --report <report.json> --out <new-run>
python dat_native.py --root <new-root> run --component report --report <report.json> --inventory <inventory.json> --out <new-run> --excel
```
The `--input` file is a temporary file written by the agent from the actual installed resource, NOT a user upload. Preserve exact UTF-8; hash matching normalization only. For group `coverage`, stage `dat_session.py` directly or recover with independent-recovery.md; for `validation`, stage only six text resources in the lock, no logo/PDF libraries required (jsonschema required); the canonical V2.2 CLI `validate` invokes baseline plus stability checks. For `report`, stage the additional wrapper, runtime lock, requirements, approved logo. Recover logo via existing independent-recovery.md if binary not mounted. Do not download/expose logo. Canonical wrapper retains original 2.6.2 logic and visual review. Coverage independent ledger mandatory for COMPLETE. A DRAFT can validate with gaps; validity is not technical completeness. The `report` group only yields PENDING_VISUAL_REVIEW after actual file and canonical checks; use existing attest path after genuine visual review, not automatic attest. Never use old outputs or generate a substitute branded logo.

## Text groups when the archive or individual transfer is unavailable
In `native-lock.json`, read `transfer_groups.validation.parts` or `transfer_groups.report-extra.parts` in listed order. Transfer each installed text part to a temporary file with its exact name. Verify each file's listed byte count and SHA-256 after stripping surrounding ASCII whitespace. Use ordered filenames from the lock, with no ellipsis or wrapper. Each part is at most 6,144 bytes. The gateway validates the complete member set and each original file hash before staging. The command is safe to repeat with the same verified files. Files staged through the individual route are still accepted if they match the same pins.

```
python dat_native.py --root <new-root> stage-group --group validation --parts <validation parts in lock order>
python dat_native.py --root <same-root> run --component validation --report <report.json> --out <new-validation-run>
python dat_native.py --root <same-root> stage-group --group report-extra --parts <report-extra parts in lock order>
python dat_native.py --root <same-root> run --component report --report <report.json> --inventory <inventory.json> --out <new-report-run>
```

The validation group contains six original text resources. Report-extra completes the wrapper group with the original runtime lock, requirements, approved logo and coverage verifier. For a fallback DRAFT needing only the logo, retain the smaller independent logo route. Inspect `diagnose` readiness under `report_with_coverage` for COMPLETE or DIRECT input. For that input, the report command also checks the coverage verifier before executing. The runtime adjudicates the actual report data and PDF as before. If transfer still fails, record the specific missing or hash-mismatched part or resource.

## Fallback / logging
Report status per component, not a global PASS: resource readiness, actual engine output, independent coverage, canonical data validation, canonical prepare, artifact creation, visual review, data completeness, site approval. When engine runs but data missing, label EXECUTED_NOT_APPROVED + INSUFFICIENT/UNKNOWN. If canonical validator missing, apply manual checklist and generate only DRAFT; never label manual checks canonical PASS. If PDF wrapper cannot run but native artifact tool can, generate a fresh 20-section R&D-CMP-001 DRAFT (logo only exact approved bytes), review render; label actual fallback status. No COMPLETE without exact canonical checks, independently verified source completeness and visual review. A fresh host acceptance with plugin alone remains required; local tests are not host acceptance. Snapshot 0 REVIEWED SKU unchanged; never fabricate review attestations. No write to public repository in a research task.
