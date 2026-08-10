from pathlib import Path
import json, re, sys, hashlib

ROOT = Path(__file__).resolve().parents[1]

required = [
    ROOT / "README.md",
    ROOT / ".gitignore",
    ROOT / "LICENSE",
    ROOT / "CONTRIBUTING.md",
    ROOT / "SECURITY.md",
    ROOT / "CHANGELOG.md",
    ROOT / "CREDENTIAL_ROTATION_REQUIRED.md",
    ROOT / "PORTFOLIO_LINKING_ACTION.md",
    ROOT / "GITHUB_ABOUT_ACTION.md",
    ROOT / "FINAL_HANDOFF.md",
    ROOT / "INDEPENDENT_REVIEW_PROMPT_FINAL.md",
    ROOT / "SHA256SUMS.txt",
    ROOT / ".github/workflows/portfolio-remediation-validation.yml",
    ROOT / "scripts/checksums.py",
    ROOT / "scripts/validate_graph_invariants.py",
    ROOT / "scripts/validate_remediation.py",
    ROOT / "tests/offline_exact_node_tests.js",
    ROOT / "evidence/offline-exact-node-test-results.json",
    ROOT / "workflows/VANTIX-Agile-Delivery-Admin-Workload-Sentinel-v1.1.3-public.json",
    ROOT / "docs/FREEZE_GAP_MATRIX.md",
    ROOT / "docs/GITHUB_PRESENTATION_CHECKLIST.md",
    ROOT / "docs/OFFLINE_TEST_EVIDENCE.md",
    ROOT / "docs/PLAIN_LANGUAGE_SUMMARY.md",
    ROOT / "docs/AUDIENCE_GUIDE.md",
    ROOT / "docs/ARCHITECTURE_VERIFICATION.md",
    ROOT / "docs/EVIDENCE_PROVENANCE.md",
    ROOT / "docs/SECURITY_EVIDENCE_BOUNDARY.md",
    ROOT / "docs/PMP_AI_GOVERNANCE_MAPPING.md",
    ROOT / "docs/AGILE_TRACEABILITY.md",
    ROOT / "docs/COMPETITIVE_POSITIONING.md",
    ROOT / "docs/QUALITY_SCORECARD.md",
]

errors=[]
for p in required:
    if not p.exists(): errors.append(f"Missing required artifact: {p.relative_to(ROOT)}")

# JSON integrity.
for p in ROOT.rglob("*.json"):
    try: json.loads(p.read_text(encoding="utf-8"))
    except Exception as e: errors.append(f"JSON parse failure: {p.relative_to(ROOT)}: {e}")

# Workflow structure and hash.
wf=ROOT / "workflows/VANTIX-Agile-Delivery-Admin-Workload-Sentinel-v1.1.3-public.json"
if wf.exists():
    data=json.loads(wf.read_text(encoding="utf-8"))
    nodes=data.get("nodes",[])
    if len(nodes)!=37: errors.append(f"Unexpected public workflow node count: {len(nodes)} (expected 37)")
    edges=0
    for value in data.get("connections",{}).values():
        for groups in value.values():
            for group in groups: edges += len(group)
    if edges!=34: errors.append(f"Unexpected public workflow edge count: {edges} (expected 34)")

# Banned maturity/endorsement wording.
banned=[r"\bMcKinsey-standard\b",r"\bMcKinsey-style\b",r"\bproduction-ready\b",r"\bindependent audit\b",r"\bexternally certified\b",r"\bno competitor does this\b"]
for p in ROOT.rglob("*.md"):
    # Standards may quote prohibited wording while explicitly banning it; they are policy text, not portfolio claims.
    if "standards" in p.relative_to(ROOT).parts:
        continue
    text=p.read_text(encoding="utf-8",errors="ignore")
    for pat in banned:
        for ln in [ln for ln in text.splitlines() if re.search(pat,ln,re.I)]:
            low=ln.lower()
            if any(x in low for x in ["does not claim","not production-ready","do not","does not prove","not an","without evidence"]): continue
            errors.append(f"Review banned wording in {p.relative_to(ROOT)}: {ln.strip()[:160]}")

# Secret scan across public textual/code artifacts. Avoid scanning ledger itself.
text_suffixes={'.md','.json','.py','.yml','.yaml','.txt','.js','.html','.htm','.sh','.toml','.ini','.cfg','.conf'}
secret_patterns=[
    ("Gemini/Google API key", r"AIza[0-9A-Za-z\-_]{20,}"),
    ("OpenAI-style key", r"sk-[0-9A-Za-z]{20,}"),
    ("Private key header", r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----"),
    ("API-key assignment", r"(?i)(?:api[_-]?key|apikey|access[_-]?token|secret[_-]?key)\s*[:=]\s*['\"]?[A-Za-z0-9_\-\.]{20,}"),
    ("Key query parameter", r"(?i)[?&](?:key|api_key|apikey|access_token)=[A-Za-z0-9_\-\.]{20,}"),
]
for p in ROOT.rglob('*'):
    if not p.is_file() or p.name=='SHA256SUMS.txt' or '__pycache__' in p.parts: continue
    if p.suffix.lower() not in text_suffixes and p.name not in {'.env','.npmrc'}: continue
    text=p.read_text(encoding='utf-8',errors='ignore')
    for label,pat in secret_patterns:
        if re.search(pat,text): errors.append(f"Possible committed secret pattern ({label}): {p.relative_to(ROOT)}")

# GitHub-like heading slug helper for anchors.
def slugify(s):
    s=re.sub(r'`([^`]*)`',r'\1',s)
    s=re.sub(r'<[^>]+>','',s)
    s=s.strip().lower()
    s=re.sub(r'[^\w\- ]','',s,flags=re.UNICODE)
    s=re.sub(r'\s+','-',s)
    return s

def anchors_for(md):
    counts={}; anchors=set()
    for line in md.read_text(encoding='utf-8',errors='ignore').splitlines():
        m=re.match(r'^#{1,6}\s+(.+?)\s*#*$',line)
        if not m: continue
        base=slugify(m.group(1))
        if not base: continue
        n=counts.get(base,0); counts[base]=n+1
        anchors.add(base if n==0 else f"{base}-{n}")
    return anchors

anchor_cache={}
md_link=re.compile(r'(?<!!)\[[^\]]+\]\(([^)]+)\)')
for p in ROOT.rglob('*.md'):
    text=p.read_text(encoding='utf-8',errors='ignore')
    for raw in md_link.findall(text):
        target=raw.strip().split()[0].strip('<>')
        if not target or target.startswith(('http://','https://','mailto:')): continue
        pathpart,sep,anchor=target.partition('#')
        resolved=p if pathpart=='' else (p.parent/pathpart).resolve()
        try: resolved.relative_to(ROOT.resolve())
        except ValueError:
            errors.append(f"Markdown link escapes package: {p.relative_to(ROOT)} -> {target}"); continue
        if not resolved.exists():
            errors.append(f"Broken internal Markdown link: {p.relative_to(ROOT)} -> {target}"); continue
        if anchor and resolved.suffix.lower()=='.md':
            if resolved not in anchor_cache: anchor_cache[resolved]=anchors_for(resolved)
            if anchor.lower() not in anchor_cache[resolved]:
                errors.append(f"Broken Markdown anchor: {p.relative_to(ROOT)} -> {target}")

# Offline evidence integrity + source hash.
offline=ROOT/'evidence/offline-exact-node-test-results.json'
if offline.exists() and wf.exists():
    obj=json.loads(offline.read_text(encoding='utf-8'))
    if obj.get('evidenceClass')!='OFFLINE_EXACT_NODE_CODE_EXECUTION': errors.append('Offline test evidence class is missing or overstated')
    if obj.get('n8nRuntimeExecution') is not False: errors.append('Offline test evidence must explicitly state n8nRuntimeExecution=false')
    if (obj.get('testCount'),obj.get('passCount'),obj.get('failCount'))!=(9,9,0): errors.append('Offline exact-node evidence is not 9/9 PASS')
    actual_hash=hashlib.sha256(wf.read_bytes()).hexdigest()
    if obj.get('workflowSha256')!=actual_hash: errors.append('Offline evidence workflowSha256 does not match supplied public workflow')

# Scorecard machine check.
#
# BUG FOUND IN INDEPENDENT REVIEW (v5 -> v6): this check recomputed the sum
# of the 11 dimension rows and compared it to a number hardcoded in this
# script (94) -- but never read or verified the document's own printed
# "**Total**" row against that recomputed sum. Confirmed by leaving all 11
# dimension rows untouched and changing only the printed Total from 94 to
# 150: the script still printed "VALIDATION PASSED ... = 100 weight / 94
# score" even though the document visibly said 150. Fixed below: the
# printed Total row is now parsed and cross-checked against the recomputed
# sum directly, instead of relying on a hardcoded constant that has to be
# remembered and manually kept in sync every time the score changes.
scorecard=ROOT/'docs/QUALITY_SCORECARD.md'
if scorecard.exists():
    rows=[]
    total_row=None
    for line in scorecard.read_text(encoding='utf-8').splitlines():
        m=re.match(r'^\|\s*([^|*][^|]*?)\s*\|\s*(\d+)\s*\|\s*(\d+)\s*\|',line)
        if m and m.group(1).strip() not in {'Dimension'}:
            rows.append((m.group(1).strip(),int(m.group(2)),int(m.group(3))))
            continue
        # Bold total row, e.g. "| **Total** | **100** | **94** | ... |"
        tm=re.match(r'^\|\s*\*\*Total\*\*\s*\|\s*\*\*(\d+)\*\*\s*\|\s*\*\*(\d+)\*\*\s*\|',line)
        if tm:
            total_row=(int(tm.group(1)),int(tm.group(2)))
    if len(rows)<11:
        errors.append(f"Scorecard parser found only {len(rows)} scored dimensions (expected at least 11)")
    else:
        dims=rows[:11]
        w=sum(x[1] for x in dims); s=sum(x[2] for x in dims)
        if w!=100: errors.append(f"Scorecard dimension weights total {w}, expected 100")
        if total_row is None:
            errors.append("Scorecard: could not find a parseable '**Total**' row to cross-check against the dimension sum")
        else:
            total_w,total_s=total_row
            if total_w!=w:
                errors.append(f"Scorecard printed Total weight ({total_w}) does not match the sum of the 11 dimension weights ({w})")
            if total_s!=s:
                errors.append(f"Scorecard printed Total score ({total_s}) does not match the sum of the 11 dimension scores ({s})")

if errors:
    print('VALIDATION FAILED')
    for e in errors: print('-',e)
    sys.exit(1)
print('VALIDATION PASSED')
print('- Required final merge artifacts present')
print('- Public workflow JSON parses; structure = 37 nodes / 34 edges')
print('- Maturity/endorsement wording gate passed')
print('- Expanded secret-pattern scan passed')
print('- Internal Markdown file links and anchors resolve')
print('- Offline evidence source hash reconciles to workflow')
print(f'- Scorecard arithmetic reconciles: dimensions sum to {w} weight / {s} score, matching the printed Total row')
