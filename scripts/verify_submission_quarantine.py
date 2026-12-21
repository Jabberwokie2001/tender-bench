import hashlib, pathlib, re, sys

LINE_RE = re.compile(r'^-\s+([A-Za-z0-9._-]+):\s*([0-9a-fA-F]{64})\s*$')

def verify_quarantine(scroll_text: str, qdir: pathlib.Path) -> dict[str, str]:
    root = qdir.resolve()
    expected: dict[str, str] = {}
    for raw in scroll_text.splitlines():
        m = LINE_RE.match(raw.strip())
        if m:
            expected[m.group(1)] = m.group(2).lower()
    if not expected:
        return {'_manifest': 'FAIL:no_sha256_entries'}
    results: dict[str, str] = {}
    for name, want in expected.items():
        fp = (root / name).resolve()
        if fp.parent != root or not fp.is_file():
            results[name] = 'FAIL:missing_or_escaped'
            continue
        got = hashlib.sha256(fp.read_bytes()).hexdigest()
        results[name] = 'PASS' if got == want else f'FAIL:sha_mismatch:{got[:12]}'
    return results

if __name__ == '__main__':
    txt = pathlib.Path(sys.argv[1]).read_text(encoding='utf-8')
    print(verify_quarantine(txt, pathlib.Path(sys.argv[2])))
