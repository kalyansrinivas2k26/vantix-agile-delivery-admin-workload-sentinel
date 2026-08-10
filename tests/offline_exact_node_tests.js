const fs = require('fs');
const crypto = require('crypto');

const workflowPath = process.argv[2] || 'workflows/VANTIX-Agile-Delivery-Admin-Workload-Sentinel-v1.1.3-public.json';
const workflow = JSON.parse(fs.readFileSync(workflowPath,'utf8'));

function node(name) {
  const n = workflow.nodes.find(n => n.name === name);
  if (!n) throw new Error(`node_not_found:${name}`);
  return n;
}

function runItemsCode(name, items, dollarFn) {
  const code = node(name).parameters.jsCode;
  const fn = new Function('items', '$', code);
  return fn(items, dollarFn || (() => ({all: () => []})));
}

function runInputCode(name, inputItems) {
  const code = node(name).parameters.jsCode;
  const fn = new Function('$input', code);
  return fn({all: () => inputItems});
}

function runDollarItemsCode(name, items, contexts) {
  const code = node(name).parameters.jsCode;
  const dollar = (nodeName) => ({all: () => contexts[nodeName] || []});
  const fn = new Function('items', '$', code);
  return fn(items, dollar);
}

const tests = [];
function test(id, fn) {
  try {
    tests.push({id, status:'PASS', details:fn()});
  } catch (e) {
    tests.push({id, status:'FAIL', error:e.stack || String(e)});
  }
}

const approvalContext = {
  approvalRequest: {
    approvalRequestId:'APR-1',
    intakeId:'INT-2026-000101',
    storyId:'STORY-1'
  }
};

function runApproval(decision) {
  return runDollarItemsCode(
    '05: Human Approval Gate (fail-closed)',
    [{json:{humanDecision:decision}}],
    {'Prepare Human Approval':[{json:approvalContext}]}
  )[0].json;
}

test('OT-APP-01_valid_demo_identity_field_approval', () => {
  const out = runApproval({
    status:'approved',
    decidedBy:'portfolio-reviewer@example.com',
    decidedAt:'2026-08-09T10:00:00Z',
    approvalRequestId:'APR-1',
    intakeId:'INT-2026-000101',
    storyId:'STORY-1',
    reworkFlagged:false
  });
  if (out.approvalGranted !== true || out.routeTo !== 'backlog_write') throw new Error(JSON.stringify(out));
  return {
    approvalGranted:out.approvalGranted,
    routeTo:out.routeTo,
    decidedBy:out.humanApproval.decidedBy,
    evidenceBoundary:'required identity field; not authenticated identity proof'
  };
});

test('OT-APP-02_story_identity_mismatch_fails_closed', () => {
  const out = runApproval({
    status:'approved',
    decidedBy:'portfolio-reviewer@example.com',
    decidedAt:'2026-08-09T10:00:00Z',
    approvalRequestId:'APR-1',
    intakeId:'INT-2026-000101',
    storyId:'STORY-WRONG',
    reworkFlagged:false
  });
  if (out.approvalGranted !== false || out.routeTo !== 'no_backlog_write' || !out.approvalErrors.includes('storyId_mismatch')) throw new Error(JSON.stringify(out));
  return {approvalGranted:out.approvalGranted, routeTo:out.routeTo, approvalErrors:out.approvalErrors};
});

test('OT-APP-03_missing_decider_fails_closed', () => {
  const out = runApproval({
    status:'approved',
    decidedAt:'2026-08-09T10:00:00Z',
    approvalRequestId:'APR-1',
    intakeId:'INT-2026-000101',
    storyId:'STORY-1',
    reworkFlagged:false
  });
  if (out.approvalGranted !== false || !out.approvalErrors.includes('decidedBy_missing')) throw new Error(JSON.stringify(out));
  return {approvalGranted:out.approvalGranted, routeTo:out.routeTo, approvalErrors:out.approvalErrors};
});

test('OT-APP-04_rejected_never_writes', () => {
  const out = runApproval({
    status:'rejected',
    decidedBy:'portfolio-reviewer@example.com',
    decidedAt:'2026-08-09T10:00:00Z',
    approvalRequestId:'APR-1',
    intakeId:'INT-2026-000101',
    storyId:'STORY-1',
    reworkFlagged:false
  });
  if (out.approvalGranted !== false || out.routeTo !== 'no_backlog_write') throw new Error(JSON.stringify(out));
  return {approvalGranted:out.approvalGranted, routeTo:out.routeTo, reason:out.approvalReason};
});

test('OT-AI-01_malformed_story_json_fails_closed', () => {
  const base = {
    normalized:{intakeId:'INT-2026-000101'},
    priorityScore:0.5,
    riskIndex:1,
    workloadImpact:{}
  };
  const raw = {candidates:[{content:{parts:[{text:'{this is not json'}]}}]};
  const out = runDollarItemsCode(
    'Validate AI Story Draft (schema check)',
    [{json:raw}],
    {'04: Priority / Risk / Workload Scoring':[{json:base}]}
  )[0].json;
  if (out.storyDraftValid !== false || out.routeTo !== 'human_review_invalid_ai_output') throw new Error(JSON.stringify(out));
  return {
    storyDraftValid:out.storyDraftValid,
    routeTo:out.routeTo,
    validationErrors:out.storyDraftValidationErrors
  };
});

test('OT-AI-02_malformed_critique_json_fails_closed', () => {
  const base = {
    normalized:{intakeId:'INT-2026-000101'},
    storyDraft:{storyId:'STORY-1',intakeId:'INT-2026-000101'},
    storyDraftValid:true
  };
  const raw = {candidates:[{content:{parts:[{text:'not-json'}]}}]};
  const out = runDollarItemsCode(
    'Validate AI Critique (schema check)',
    [{json:raw}],
    {'Validate AI Story Draft (schema check)':[{json:base}]}
  )[0].json;
  if (out.critiqueValid !== false || out.critiqueSafeToReview !== false || out.routeTo !== 'human_review_invalid_critique') throw new Error(JSON.stringify(out));
  return {
    critiqueValid:out.critiqueValid,
    critiqueSafeToReview:out.critiqueSafeToReview,
    routeTo:out.routeTo,
    validationErrors:out.critiqueValidationErrors
  };
});

test('OT-VER-01_valid_acceptance_evidence_matches', () => {
  const ac = 'Users cannot save a Closed Won Opportunity without a Close Date.';
  const item = {json:{
    acceptanceCriteria:[ac],
    completionEvidence:[{
      evidenceId:'EV-1',
      linkedAcceptanceCriterion:ac,
      evidenceType:'test_result',
      evidenceReference:'TEST-1',
      verifiedBy:'reviewer@example.com',
      verifiedAt:'2026-08-09T10:00:00Z',
      verificationResult:'pass'
    }]
  }};
  const out = runItemsCode('06: Verify Completed Work Against Acceptance Criteria',[item])[0].json.verification;
  if (out.status !== 'verified_match' || out.outcomeMatch !== true) throw new Error(JSON.stringify(out));
  return {status:out.status, outcomeMatch:out.outcomeMatch, matchedCriteria:out.matchedCriteria};
});

test('OT-VER-02_missing_evidence_not_completed', () => {
  const ac = 'Users cannot save a Closed Won Opportunity without a Close Date.';
  const out = runItemsCode(
    '06: Verify Completed Work Against Acceptance Criteria',
    [{json:{acceptanceCriteria:[ac],completionEvidence:[]}}]
  )[0].json.verification;
  if (out.status !== 'not_yet_completed') throw new Error(JSON.stringify(out));
  return {status:out.status, outcomeMatch:out.outcomeMatch};
});

test('OT-SIGMA-01_20_record_measurement_window', () => {
  const records = [];
  for (let i=0;i<20;i++) {
    records.push({json:{
      humanApproval:{status:i===0?'rejected':'approved',reworkFlagged:false},
      verification:{status:i===1?'verified_mismatch':'verified_match'},
      duplicateCheck:{isDuplicate:i===2},
      _duplicateCaughtPreReview:i===2?false:true,
      cycleTimeHours:i+1
    }});
  }
  const out = runInputCode('07: Six Sigma Measurement Rollup',records)[0].json;
  if (
    out.qualityMetrics.unitsProcessed !== 20 ||
    out.qualityMetrics.totalDefects !== 3 ||
    out.qualityMetrics.totalOpportunities !== 80 ||
    out.qualityMetrics.dpmo !== 37500 ||
    out.controlChart.eligible !== true ||
    out.cycleTimeMetrics.observationCount !== 20
  ) throw new Error(JSON.stringify(out));

  return {
    unitsProcessed:20,
    totalDefects:3,
    totalOpportunities:80,
    dpmo:out.qualityMetrics.dpmo,
    firstPassYield:out.qualityMetrics.firstPassYield,
    observationCount:20,
    controlChartEligible:out.controlChart.eligible,
    controlChartBoundary:out.controlChart.note
  };
});

const allPass = tests.every(t => t.status === 'PASS');
const result = {
  evidenceClass:'OFFLINE_EXACT_NODE_CODE_EXECUTION',
  n8nRuntimeExecution:false,
  workflowName:workflow.name,
  workflowSha256:crypto.createHash('sha256').update(fs.readFileSync(workflowPath)).digest('hex'),
  generatedAt:new Date().toISOString(),
  testCount:tests.length,
  passCount:tests.filter(t=>t.status==='PASS').length,
  failCount:tests.filter(t=>t.status==='FAIL').length,
  tests
};

const outputPath = process.argv[3];
if (outputPath) fs.writeFileSync(outputPath, JSON.stringify(result,null,2) + '\n');
console.log(JSON.stringify(result,null,2));
if (!allPass) process.exit(1);
