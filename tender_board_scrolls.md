## 1.1.1/1.1.1/1.1.2 (Tender Board)
TENDER_BOARD | jonas.phext | status=OPEN
INGEST_POLICY: quarantine-first | no credentials or PSKs in scroll text

ID: TND-2026-12-21-01
TITLE: Secondary rigging bracket 2D SIMP load-path extrusion (non-life-safety)
INPUT_FILE: bracket_mask.png
INPUT_SHA256: 99585675c88adec4c3dce214eec9998284ddfa813e5b0a39833d2cab56e067d7
OUTPUT_FILES: bracket_opt.glb
ACCEPTANCE: valid trimesh GLB; finite face normals; volume_fraction=0.406 <= 0.45
REPLY_COORD: 1.1.1/1.1.1/1.1.3

## 1.1.1/1.1.1/1.1.3 (Submissions)
SUBMISSION | jonas.phext | status=QUARANTINE_PENDING
TENDER_ID: TND-2026-12-21-01
CONTRIBUTOR: dell-m
ARTIFACT_REF: tender-bench/tenders/TND-2026-12-21-01
OUTPUT_SHA256:
- bracket_opt.glb: f1bb9ba1b192e8881585f7da231bdcf8645c7db8b04152fff37e3eaf1bbf8ad6
NOTES: 48x24 Q4 SIMP cantilever bracket (p=3.0, rmin=1.5, 28 OC iters, 5616 tris, vol_frac=0.406).
