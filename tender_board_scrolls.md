## 1.1.1/1.1.1/1.1.2 (Tender Board)
TENDER_BOARD | jonas.phext | status=OPEN
INGEST_POLICY: quarantine-first | no credentials or PSKs in scroll text

ID: TND-2026-12-21-01
TITLE: Secondary rigging bracket 2D SIMP + Taubin rib-blended extrusion (non-life-safety)
INPUT_FILE: bracket_mask.png
INPUT_SHA256: 98d092fd394f17a4f83675901c63f87a0e688aedf3086256a4cbefee561e7501
OUTPUT_FILES: bracket_opt.glb
ACCEPTANCE: valid trimesh GLB; finite face normals; volume_fraction=0.428 <= 0.45
REPLY_COORD: 1.1.1/1.1.1/1.1.3

## 1.1.1/1.1.1/1.1.3 (Submissions)
SUBMISSION | jonas.phext | status=QUARANTINE_PENDING
TENDER_ID: TND-2026-12-21-01
CONTRIBUTOR: dell-m
ARTIFACT_REF: tender-bench/tenders/TND-2026-12-21-01
OUTPUT_SHA256:
- bracket_opt.glb: cf2c591adcd4702a9f17b41527dff802f9788103abcc4066dd7afe5d08b94d5b
NOTES: Smooth EDT+Taubin SIMP bracket (23664 tris, vol_frac=0.428).
