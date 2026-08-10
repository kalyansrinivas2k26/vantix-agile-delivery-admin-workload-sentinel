from pathlib import Path
import hashlib, sys

ROOT = Path(__file__).resolve().parents[1]
LEDGER = ROOT / "SHA256SUMS.txt"

def files():
    for p in sorted(ROOT.rglob("*")):
        if not p.is_file():
            continue
        if ".git" in p.parts or "__pycache__" in p.parts or p == LEDGER:
            continue
        yield p

def digest(p):
    h=hashlib.sha256()
    with p.open("rb") as f:
        for chunk in iter(lambda:f.read(1024*1024), b""):
            h.update(chunk)
    return h.hexdigest()

if "--write" in sys.argv:
    LEDGER.write_text("".join(f"{digest(p)}  {p.relative_to(ROOT).as_posix()}\n" for p in files()), encoding="utf-8")
    print("SHA256SUMS WRITTEN")
    raise SystemExit(0)

if not LEDGER.exists():
    print("SHA256SUMS missing")
    raise SystemExit(1)

expected={}
for line in LEDGER.read_text(encoding="utf-8").splitlines():
    if not line.strip(): continue
    sha, rel=line.split("  ",1)
    expected[rel]=sha

actual={p.relative_to(ROOT).as_posix():digest(p) for p in files()}
errs=[]
for rel, sha in actual.items():
    if rel not in expected: errs.append(f"File omitted from ledger: {rel}")
    elif expected[rel]!=sha: errs.append(f"Checksum mismatch: {rel}")
for rel in expected:
    if rel not in actual: errs.append(f"Ledger contains missing file: {rel}")

if errs:
    print("SHA256SUMS FAILED")
    for e in errs: print("-",e)
    raise SystemExit(1)
print("SHA256SUMS PASSED")
