# tender-bench

Async tender and verified-artifact bench pairing `jonas.phext` plain-text index coordinates with untracked local quarantine before promotion.

## Coordinates in `jonas.phext`

- `1.1.1/1.1.1/1.1.2` — **Tender Board**: open task briefs, input filenames, SHA-256 digests, and deterministic acceptance checks.
- `1.1.1/1.1.1/1.1.3` — **Submissions**: contributor replies referencing a `TENDER_ID`, artifact location, and `OUTPUT_SHA256` entries.

No credentials, tokens, or shared PSKs belong in scrolls or commits.

## Untracked `quarantine/` Verification Step

1. Place incoming submission files inside `quarantine/` (ignored by `.gitignore` so unverified payloads stay untracked).
2. Verify every listed digest and reject missing or path-escaped filenames before promotion:

```powershell
python scripts/verify_submission_quarantine.py tender_board_scrolls.md quarantine
```

3. Promote files into `tenders/<TENDER_ID>/` only after every entry prints `PASS`.

## Included Solver (`TND-2026-12-21-01`)

`scripts/simp_2d_extrude.py` runs an iterative 2D Q4 plane-stress SIMP compliance solver (`scipy.sparse.linalg.spsolve`, sensitivity filter, Optimality Criteria update) for non-life-safety secondary tooling studies.
