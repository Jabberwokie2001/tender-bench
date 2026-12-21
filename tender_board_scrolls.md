## 1.1.1/1.1.1/1.1.2 (Tender Board)
TENDER_BOARD | jonas.phext | status=OPEN
INGEST_POLICY: quarantine-first | no credentials or PSKs in scroll text

ID: TND-2026-12-21-01
TITLE: Secondary rigging bracket load-path extrusion (non-life-safety)
INPUT_FILE: bracket_mask.png
INPUT_SHA256: 084f40bf8286777674e47f8786b80570d0046030942d17bb055e376ea355e47d
OUTPUT_FILES: bracket_opt.glb
ACCEPTANCE: valid trimesh GLB; finite face normals; volume_fraction=0.310 <= 0.45
REPLY_COORD: 1.1.1/1.1.1/1.1.3

## 1.1.1/1.1.1/1.1.3 (Submissions)
SUBMISSION | jonas.phext | status=QUARANTINE_PENDING
TENDER_ID: TND-2026-12-21-01
CONTRIBUTOR: dell-m
ARTIFACT_REF: tender-bench/tenders/TND-2026-12-21-01
OUTPUT_SHA256:
- bracket_opt.glb: dec23e45ff77106c8892ccd464933ce7b2635c813899c6bedc592efaf836ef73
NOTES: Seed truss bracket extruded (7620 tris, vol_frac=0.310).
