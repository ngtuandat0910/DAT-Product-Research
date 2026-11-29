# DAT Acceptance Runtime v3.1.1 — GitHub distribution
This is a source distribution of the runtime, not the original ZIP byte-for-byte or the complete account plugin. Includes approved DAT logo and test fixtures; excludes historical logs, old logo, DOCX, credentials, and actual customer or SKU data. Public repository; DAT brand remains DAT's property. No license for third-party manual redistribution is implied.

From a trusted clone or the generated ZIP: `python install.py --install-deps` creates a local virtual environment and runs diagnostic preflight. Python 3.10+ is required; network and permission to install dependencies are required for first setup. On systems with the necessary packages use `python install.py` to verify and preflight without installation. Windows: `INSTALL.cmd`. Use the exact Python executable printed by installer for report, intelligence and acceptance commands. 
- `python skills/dat-report-runtime/scripts/dat_runtime.py diagnose --package .`
- `python skills/dat-acceptance-testing/scripts/dat_acceptance.py --package . --out acceptance-new --stress`
Exit 2 of acceptance can mean production BLOCKED even when software PASS; read acceptance.json. No requirement for 2D/3D drawings; dimensions and evidence remain mandatory. 
ChatGPT web needs an available executor and permission/network to fetch repository files or a supported connector-to-executor transfer. Merely connecting GitHub does not install software or mount files. Do not bypass host restrictions.
