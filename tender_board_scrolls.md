## 1.1.1/1.1.1/1.1.2 (Tender Board)
TENDER_BOARD | jonas.phext | status=OPEN
INGEST_POLICY: quarantine-first | no credentials or PSKs in scroll text

ID: TND-2026-12-21-01
TITLE: Secondary rigging bracket multi-load SIMP + low-moment splice (non-life-safety)
INPUT_FILE: bracket_mask.png
INPUT_SHA256: 8b74f32d22d7d608165cda808117bb742339330cdf73e80257aa24085bffc23b
OUTPUT_FILES: bracket_opt.glb
ACCEPTANCE: valid trimesh GLB; finite face normals; volume_fraction=0.420 <= 0.45
REPLY_COORD: 1.1.1/1.1.1/1.1.3

## 1.1.1/1.1.1/1.1.3 (Submissions)
SUBMISSION | jonas.phext | status=QUARANTINE_PENDING
TENDER_ID: TND-2026-12-21-01
CONTRIBUTOR: dell-m
ARTIFACT_REF: tender-bench/tenders/TND-2026-12-21-01
OUTPUT_SHA256:
- bracket_opt.glb: 6ca855221642c57196756249f0ae58dfb6036da81e8015deaa09c4a92cd6406b
NOTES: Multi-load Q4 SIMP (23232 tris, vol_frac=0.420, splice_col=33/48 at x=0.6875).
