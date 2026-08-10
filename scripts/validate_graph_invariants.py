from pathlib import Path
import json, sys

ROOT = Path(__file__).resolve().parents[1]
WF = ROOT / "workflows/VANTIX-Agile-Delivery-Admin-Workload-Sentinel-v1.1.3-public.json"
data = json.loads(WF.read_text(encoding="utf-8"))

errors=[]
nodes={n["name"]:n for n in data["nodes"]}
conn=data.get("connections",{})

def targets(name):
    out=[]
    for groups in conn.get(name,{}).values():
        for group in groups:
            for edge in group:
                out.append(edge["node"])
    return out

required_nodes=[
    "AI: Story Draft (Gemini/Claude — see prompts/story_draft_prompt.md)",
    "Validate AI Story Draft (schema check)",
    "AI: Independent Critique (see prompts/critique_prompt.md)",
    "Validate AI Critique (schema check)",
    "IF: Critique Safe to Human Review?",
    "Prepare Human Approval",
    "Mock Human Approval",
    "05: Human Approval Gate (fail-closed)",
    "IF: Approval Granted?",
    "Backlog Write (idempotent, simulated store)",
]
for n in required_nodes:
    if n not in nodes:
        errors.append(f"Required governed node missing: {n}")

expected_direct={
    "AI: Story Draft (Gemini/Claude — see prompts/story_draft_prompt.md)":
        ["Validate AI Story Draft (schema check)"],
    "AI: Independent Critique (see prompts/critique_prompt.md)":
        ["Validate AI Critique (schema check)"],
    "Prepare Human Approval":["Mock Human Approval"],
    "Mock Human Approval":["05: Human Approval Gate (fail-closed)"],
    "Backlog Write (idempotent, simulated store)":["08: RAID Register + Audit Trail"],
}
for src, exp in expected_direct.items():
    got=targets(src)
    if got != exp:
        errors.append(f"Unexpected direct targets for {src}: {got}; expected {exp}")

# Ensure no AI node directly targets approval gate or backlog write.
for ai in [
    "AI: Story Draft (Gemini/Claude — see prompts/story_draft_prompt.md)",
    "AI: Independent Critique (see prompts/critique_prompt.md)",
]:
    bad=set(targets(ai)) & {
        "05: Human Approval Gate (fail-closed)",
        "IF: Approval Granted?",
        "Backlog Write (idempotent, simulated store)",
    }
    if bad:
        errors.append(f"AI direct consequential path detected from {ai}: {sorted(bad)}")

# Backlog write must be reached only from Approval Granted IF.
incoming=[]
for src in conn:
    if "Backlog Write (idempotent, simulated store)" in targets(src):
        incoming.append(src)
if incoming != ["IF: Approval Granted?"]:
    errors.append(f"Unexpected incoming path(s) to backlog write: {incoming}")

# Fail-closed terminal paths must exist.
for stop in [
    "STOP: Invalid AI Output -> Human Review",
    "STOP: Critique Invalid or Adverse -> Human Resolution Queue",
    "STOP: Not Approved -> No Backlog Write",
    "STOP: Schema Failure -> Human Review",
]:
    if stop not in nodes:
        errors.append(f"Fail-closed stop node missing: {stop}")

if errors:
    print("GRAPH INVARIANTS FAILED")
    for e in errors: print("-",e)
    sys.exit(1)

print("GRAPH INVARIANTS PASSED")
print("- Story AI directly feeds deterministic story validator")
print("- Critique AI directly feeds deterministic critique validator")
print("- No AI node directly reaches approval gate or backlog write")
print("- Backlog write has only the approval-gate IF as incoming path")
print("- Fail-closed terminal paths are present")
