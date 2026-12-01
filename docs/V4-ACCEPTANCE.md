# V4 acceptance gates

Software: verify frozen v3.1.1 release, native V3.4.1 resource hashes and capsules, 18 Skills, manifest parity, deterministic ZIP. CI runs current plugin acceptance including native component tests and synthetic PDF stress. Upload logs even if blocked/failed. A successful software gate does not clear production gate. Historical results are not evidence.

Real TC01 GD200A vs C2000 and other cases require official original documents, independently reviewed exact-SKU inputs and frozen expected answers. Independent host trace, downloadable PDF, full visual review and R&D approval remain required. No claim of host acceptance based on synthetic CI. Do not merge/release as production-ready when production gate is blocked.

The historical MCP runtime stays pinned at v3.1.1; V4 packaged native components inherit V3.4.1 locks. Their intentional differences are verified against session and native manifests, not treated as drift.
