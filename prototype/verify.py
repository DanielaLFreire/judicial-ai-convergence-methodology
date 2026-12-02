#!/usr/bin/env python3
"""Rule verifier for the Data-to-AI Convergence Methodology (proof of concept).

Usage:  python3 verify.py rules.yaml record.yaml [--now 2026-12-01T12:00:00] [--json]

A *record* holds the fields that the methodology's artefacts already contain (Sinapses record,
Dataset Dossier/Seal, decision logs, Refutation Logs, dashboard). For each rule the verifier reports:
  not_triggered | defeated | ok | open | violation | undetermined (evidence missing)
Rules never decide whether a judicial act is procedurally invalid; they only check what an external
body can verify from artefacts.
"""
import ast, sys, json, argparse
from datetime import datetime, timedelta
import yaml

STATUS_RANK = {"B": 3, "M": 2, "F": 1}
STAGES = ["conception", "development", "training", "validation", "deployment", "production"]


class Missing(Exception):
    def __init__(self, name):
        self.name = name


ALLOWED = (ast.Expression, ast.BoolOp, ast.And, ast.Or, ast.UnaryOp, ast.Not, ast.USub, ast.Compare,
           ast.Eq, ast.NotEq, ast.Lt, ast.LtE, ast.Gt, ast.GtE, ast.In, ast.NotIn, ast.Is, ast.IsNot,
           ast.Name, ast.Load, ast.Constant, ast.Tuple, ast.List)


def evaluate(expr, env):
    """Safe evaluator for the small condition language (no calls, no attributes)."""
    tree = ast.parse(expr, mode="eval")
    for node in ast.walk(tree):
        if not isinstance(node, ALLOWED):
            raise ValueError("construct not allowed in rule condition: %s" % type(node).__name__)

    def ev(n):
        if isinstance(n, ast.Expression):
            return ev(n.body)
        if isinstance(n, ast.Constant):
            return n.value
        if isinstance(n, (ast.Tuple, ast.List)):
            return [ev(e) for e in n.elts]
        if isinstance(n, ast.Name):
            if n.id in ("None", "True", "False"):
                return {"None": None, "True": True, "False": False}[n.id]
            if n.id not in env or env[n.id] is _ABSENT:
                raise Missing(n.id)
            return env[n.id]
        if isinstance(n, ast.UnaryOp):
            v = ev(n.operand)
            return (not v) if isinstance(n.op, ast.Not) else -v
        if isinstance(n, ast.BoolOp):
            # short-circuit so that an absent field is only fatal if it is actually needed
            if isinstance(n.op, ast.And):
                for v in n.values:
                    if not ev(v):
                        return False
                return True
            for v in n.values:
                if ev(v):
                    return True
            return False
        if isinstance(n, ast.Compare):
            left = ev(n.left)
            for op, comp in zip(n.ops, n.comparators):
                right = ev(comp)
                if isinstance(op, ast.Eq): ok = left == right
                elif isinstance(op, ast.NotEq): ok = left != right
                elif isinstance(op, ast.Lt): ok = left < right
                elif isinstance(op, ast.LtE): ok = left <= right
                elif isinstance(op, ast.Gt): ok = left > right
                elif isinstance(op, ast.GtE): ok = left >= right
                elif isinstance(op, ast.In): ok = left in right
                elif isinstance(op, ast.NotIn): ok = left not in right
                elif isinstance(op, ast.Is): ok = left is right
                elif isinstance(op, ast.IsNot): ok = left is not right
                if not ok:
                    return False
                left = right
            return True
        raise ValueError("unsupported node")
    return ev(tree)


_ABSENT = object()


def parse_time(v):
    if v is None:
        return None
    if isinstance(v, datetime):
        return v
    return datetime.fromisoformat(str(v))


def build_env(record, params):
    env = {k: v for k, v in record.items() if k not in ("justifications",)}
    env.update(params)
    # derived fields (kept explicit so that an auditor can see how they are computed)
    stage = record.get("stage")
    if stage in STAGES:
        env["stage_index"] = STAGES.index(stage)
    if record.get("eod") is not None:
        env["abs_eod"] = abs(record["eod"])
    env["correction_deadline_days"] = record.get("cniaj_deadline_days", params["default_correction_days"])
    for t in ("precedent_date", "coherence_review_started_date", "adverse_event_identified_at",
              "adverse_event_reported_at"):
        if t in env and env[t] is not None:
            env[t] = parse_time(env[t])
    return env


def valid_justification(rule, record):
    """A defeater counts only if filed on Sinapses and approved, and never against a binding rule."""
    if not rule.get("defeasible", False):
        return False, "rule is not defeasible"
    j = (record.get("justifications") or {}).get(rule["id"])
    if not j:
        return False, "no justification"
    if not j.get("filed_on_sinapses"):
        return False, "justification not filed on Sinapses"
    if not j.get("approved_by"):
        return False, "justification not approved by the competent body"
    return True, "valid (approved by %s)" % j["approved_by"]


def check_deadline(dl, env, now):
    start = env.get(dl["start_field"])
    if start is None:
        raise Missing(dl["start_field"])
    delta = timedelta(days=dl.get("days", 0), hours=dl.get("hours", 0))
    due = start + delta
    done = env.get(dl.get("done_field"))   # absent -> None -> pending/overdue
    if done is not None:
        return "met_late" if done > due else "met", due
    return ("overdue" if now > due else "pending"), due


def run_rule(rule, env, record, params, now):
    out = {"id": rule["id"], "status": rule["status"], "anchor": rule["anchor"], "text": rule["text"],
           "result": None, "consequences": [], "missing": []}
    try:
        triggered = evaluate(rule["when"], env)
    except Missing as m:
        out["result"] = "undetermined"
        out["missing"].append(m.name)
        return out
    if not triggered:
        out["result"] = "not_triggered"
        return out
    ok, why = valid_justification(rule, record)
    if ok:
        out["result"] = "defeated"
        out["defeater"] = why
        return out
    if (record.get("justifications") or {}).get(rule["id"]):
        out["defeater_rejected"] = why
    worst = "ok"
    for c in rule["consequences"]:
        entry = {"op": c["op"], "action": c["action"]}
        try:
            if "applies_if" in c and not evaluate(c["applies_if"], env):
                continue
            if c["op"] == "F":
                violated = evaluate(c["violated_when"], env)
                entry["state"] = "violated" if violated else "in_force"
            elif c["op"] == "O":
                try:
                    sat = bool(evaluate(c["satisfied_when"], env)) if "satisfied_when" in c else False
                except Missing:
                    sat = False   # absent completion evidence means "not done", not "unknown"
                dl_state = None
                if "deadline" in c:
                    dl_state, due = check_deadline(c["deadline"], env, now)
                    entry["due"] = due.isoformat()
                    entry["deadline_state"] = dl_state
                if sat or dl_state in ("met", "met_late"):
                    entry["state"] = "satisfied" if dl_state != "met_late" else "satisfied_late"
                elif dl_state == "overdue":
                    entry["state"] = "overdue"
                else:
                    entry["state"] = "open"
            else:  # S: status declaration
                entry["state"] = "declared"
        except Missing as m:
            entry["state"] = "undetermined"
            entry["missing"] = m.name
            out["missing"].append(m.name)
        out["consequences"].append(entry)
        if entry["state"] in ("violated", "overdue", "satisfied_late"):
            worst = "violation"
        elif entry["state"] in ("open", "declared") and worst != "violation":
            worst = "open"
        elif entry["state"] == "undetermined" and worst == "ok":
            worst = "undetermined"
    out["result"] = worst
    return out


def consolidate(results, rules, sev):
    """Precedence B > M; [F] (de lege ferenda) rules are advisory and never control or declare
    critical non-conformity. Among live consequences the most restrictive action controls;
    ties are broken by normative status."""
    live, advisory = [], []
    for res in results:
        if res["result"] in ("not_triggered", "defeated", "undetermined"):
            continue
        for c in res["consequences"]:
            is_live = (c["op"] in ("O", "S") and c["state"] in ("open", "declared", "overdue")) or \
                      (c["op"] == "F" and c["state"] == "violated")
            if not is_live:
                continue
            item = (STATUS_RANK[res["status"]], sev.get(c["action"], 0), res["id"], c)
            (advisory if res["status"] == "F" else live).append(item)
    live.sort(key=lambda t: (-t[1], -t[0], t[2]))
    controlling, tied = None, []
    if live:
        top = live[0][1]
        stname = {v: k for k, v in STATUS_RANK.items()}
        tied = [{"rule": rid, "action": c["action"], "status": stname[st]} for st, sv, rid, c in live if sv == top]
        controlling = tied[0]
    fmt = lambda lst: [{"rule": rid, "op": c["op"], "action": c["action"], "state": c["state"]} for _, _, rid, c in lst]
    return {"critical_non_conformity": any(c["action"] == "critical_nc" for _, _, _, c in live),
            "controlling_response": controlling, "controlling_responses": tied,
            "open_actions": fmt(live), "advisory_F": fmt(advisory)}


def verify(rules_doc, record, now):
    params = rules_doc["params"]
    env = build_env(record, params)
    results = [run_rule(r, env, record, params, now) for r in rules_doc["rules"]]
    summary = consolidate(results, rules_doc["rules"], rules_doc["action_severity"])
    gaps = sorted({m for r in results for m in r["missing"]})
    counts = {}
    for r in results:
        counts[r["result"]] = counts.get(r["result"], 0) + 1
    return {"system": record.get("system_id"), "now": now.isoformat(), "counts": counts,
            "summary": summary, "evidence_gaps": gaps, "rules": results}


def render(report):
    L = ["System: %s   (evaluated at %s)" % (report["system"], report["now"]), "-" * 72]
    for r in report["rules"]:
        if r["result"] == "not_triggered":
            continue
        shown = r["result"].upper()
        if shown == "VIOLATION" and r["status"] != "B":
            shown = "NON-CONFORMING"   # methodological or de lege ferenda, not a legal violation
        L.append("[%s] %-6s %-13s %s" % (r["status"], r["id"], shown, r["anchor"]))
        if r.get("defeater"):
            L.append("       defeated: " + r["defeater"])
        if r.get("defeater_rejected"):
            L.append("       justification rejected: " + r["defeater_rejected"])
        for c in r["consequences"]:
            extra = "  due " + c["due"] if "due" in c else ""
            L.append("       %s %-20s %s%s" % (c["op"], c["action"], c["state"], extra))
        if r["missing"]:
            L.append("       evidence missing: " + ", ".join(sorted(set(r["missing"]))))
    L.append("-" * 72)
    s = report["summary"]
    c = report["counts"]
    L.append("Rules: %s   |   undetermined: %s   evidence gaps: %d" % (
        ", ".join("%s=%s" % (k, v) for k, v in sorted(c.items())), c.get("undetermined", 0), len(report["evidence_gaps"])))
    L.append("Critical non-conformity: %s" % s["critical_non_conformity"])
    crs = s["controlling_responses"]
    L.append("Controlling response(s): %s" % ("; ".join("%s (rule %s, %s)" % (c["action"], c["rule"], c["status"]) for c in crs) if crs else "none"))
    if s["advisory_F"]:
        L.append("Advisory ([F], not binding): " + ", ".join("%s/%s" % (a["rule"], a["action"]) for a in s["advisory_F"]))
    if report["evidence_gaps"]:
        L.append("Evidence gaps          : " + ", ".join(report["evidence_gaps"]))
    return "\n".join(L)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("rules"); ap.add_argument("record")
    ap.add_argument("--now", required=True, help="evaluation time, ISO 8601 (mandatory: findings depend on it)"); ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    rules = yaml.safe_load(open(a.rules)); record = yaml.safe_load(open(a.record))
    now = parse_time(a.now)
    rep = verify(rules, record, now)
    print(json.dumps(rep, indent=2, default=str) if a.json else render(rep))


if __name__ == "__main__":
    main()
