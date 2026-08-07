import json, pathlib, re, sys
root=pathlib.Path(__file__).resolve().parents[1]
errors=[]; workflows=[]
secret_patterns=[r'AIza[0-9A-Za-z_-]{20,}',r'Bearer\s+[A-Za-z0-9._~+/=-]{20,}',r'-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----']
for p in sorted((root/'workflows').glob('*.json')):
    try:d=json.loads(p.read_text())
    except Exception as e: errors.append(f'{p.name}: invalid JSON {e}'); continue
    nodes=d.get('nodes',[]); names=[n.get('name') for n in nodes]; con=d.get('connections',{})
    targets=[]; broken=[]
    for src,outs in con.items():
        if src not in names: broken.append(src)
        for ports in outs.values():
            for port in ports:
                for edge in port:
                    targets.append(edge.get('node'))
                    if edge.get('node') not in names: broken.append(edge.get('node'))
    meta_leaks=[k for k in ('id','versionId') if k in d]
    if isinstance(d.get('meta'),dict) and d.get('meta'): meta_leaks.append('meta')
    txt=p.read_text(errors='ignore')
    secret_hits=[pat for pat in secret_patterns if re.search(pat,txt,re.I)]
    item={'file':p.name,'jsonValid':True,'activeFalse':d.get('active') is False,'nodeCount':len(nodes),'connectionEdgeCount':len(targets),'duplicateNodeNames':len(names)!=len(set(names)),'brokenTargets':broken,'publicMetadataAbsent':not meta_leaks,'secretPatternHits':secret_hits,'mockHumanApprovalPresent':'Mock Human Approval' in names,'obsoleteWaitNodePresent':any((n or '').startswith('WAIT:') for n in names)}
    workflows.append(item)
    if not all([item['activeFalse'],not item['duplicateNodeNames'],not broken,item['publicMetadataAbsent'],not secret_hits,item['mockHumanApprovalPresent'],not item['obsoleteWaitNodePresent']]): errors.append(f'{p.name}: structural/security control failed')
(root/'validation'/'structural-validation.json').write_text(json.dumps({'status':'PASS' if not errors else 'FAIL','workflows':workflows,'errors':errors},indent=2)+'\n')
(root/'validation'/'security-scan.json').write_text(json.dumps({'status':'PASS' if not any(w['secretPatternHits'] for w in workflows) else 'FAIL','workflows':[{'file':w['file'],'secretPatternHits':w['secretPatternHits']} for w in workflows]},indent=2)+'\n')
required=['README.md','CHANGELOG.md','SECURITY.md','docs/executive-brief.md','docs/architecture.md','docs/quality-scorecard.md','docs/security-threat-model.md','docs/pmp-governance.md','docs/agile-delivery.md','docs/six-sigma-measurement.md','docs/final-signoff-gates.md','docs/evidence-index.md','docs/test-catalogue.md','reports/executive-dashboard.html']
missing=[x for x in required if not (root/x).exists()]
brief=(root/'docs/executive-brief.md').read_text()
checks={'requiredFilesPresent':not missing,'businessOutcomeBeforeHeading':not brief.startswith('#'),'limitationsPresent':"# 6. What This Doesn't Prove Yet" in brief,'issueTreePresent':'MECE issue tree' in (root/'docs/architecture.md').read_text(),'scorecardTotal100':'**Total** | **100**' in (root/'docs/quality-scorecard.md').read_text(),'owaspRiskLensesPresent':all(x in (root/'docs/security-threat-model.md').read_text() for x in ['Prompt injection','Insecure output handling','Sensitive-information disclosure','Excessive agency']),'pmiMappingPresent':'PMI AI area named in the standard' in (root/'docs/pmp-governance.md').read_text(),'signoffGatesPresent':all(x in (root/'docs/final-signoff-gates.md').read_text() for x in ['Engineering','Security','Measurement','Business value','External feedback','Recruiter readability'])}
(root/'validation'/'documentation-standard-check.json').write_text(json.dumps({'status':'PASS' if all(checks.values()) else 'FAIL','checks':checks,'missing':missing},indent=2)+'\n')
banned=[r'McKinsey-standard',r'McKinsey-style',r'McKinsey-level',r'no competitor does this',r'genuinely unique',r'production-ready',r'independent audit',r'independent external audit']
hits=[]
for p in list(root.rglob('*.md'))+list(root.rglob('*.html')):
    if 'standards/' in p.as_posix(): continue
    txt=p.read_text(errors='ignore')
    for pattern in banned:
        for m in re.finditer(pattern,txt,re.I): hits.append({'file':str(p.relative_to(root)),'term':pattern,'offset':m.start()})
(root/'validation'/'wording-scan.json').write_text(json.dumps({'status':'PASS' if not hits else 'FAIL','hits':hits},indent=2)+'\n')
if errors or missing or not all(checks.values()) or hits: sys.exit(1)
