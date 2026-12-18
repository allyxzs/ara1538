"""ARA 1538 Health Plan Rights — core logic, stdlib only."""
import json
from datetime import date, timedelta

DEMO = json.loads("{\"referenceDate\": \"2026-12-18\", \"denialDate\": \"2026-12-08\", \"appealWindowDays\": 30, \"treatment\": \"MRI with contrast (fictional)\", \"documents\": [{\"label\": \"Written denial letter\", \"required\": true, \"done\": true}, {\"label\": \"Doctor report and prescription\", \"required\": true, \"done\": true}, {\"label\": \"Contract / coverage excerpt\", \"required\": true, \"done\": false}, {\"label\": \"Previous exam results\", \"required\": true, \"done\": false}, {\"label\": \"Protocol numbers log\", \"required\": false, \"done\": true}]}")

def _d(s):
    try:
        return date.fromisoformat(s)
    except Exception:
        raise ValueError(f"date must be YYYY-MM-DD: {s}")

def analyze(data):
    docs = data.get("documents") or []
    if not docs:
        raise ValueError("no documents")
    ref, denial = _d(data["referenceDate"]), _d(data["denialDate"])
    window = int(data.get("appealWindowDays") or 30)
    if window <= 0:
        raise ValueError("appealWindowDays must be positive")
    deadline = denial + timedelta(days=window)
    days_left = (deadline - ref).days
    req_total = req_done = done = 0
    rows = []
    for doc in docs:
        if not doc.get("label"):
            raise ValueError("document label required")
        if doc.get("done"):
            done += 1
        if doc.get("required"):
            req_total += 1
            if doc.get("done"):
                req_done += 1
        status = "done" if doc.get("done") else ("missing" if doc.get("required") else "pending")
        rows.append({"name": doc["label"],
                      "detail": "required document" if doc.get("required") else "optional document",
                      "status": status, "value": 1 if doc.get("done") else 0})
    rows.sort(key=lambda r: 0 if r["status"] == "missing" else 1)
    pct = round(req_done * 100 / req_total) if req_total else 100
    if days_left < 0:
        status = "overdue"
    elif days_left <= 7:
        status = "urgent"
    elif pct == 100:
        status = "ready"
    else:
        status = "in_progress"
    outline = [
        "1. Identify the denial and its stated grounds",
        "2. Attach doctor report, prescription and prior exams",
        "3. Cite the contract clause / coverage-list item",
        "4. Ask for reconsideration before the deadline",
        "5. Keep protocol numbers and copies of everything",
    ]
    return {
        "headline": f"{days_left}d", "status": status,
        "metrics": [
            {"label": "Treatment (fictional demo)", "value": str(data.get("treatment", "—"))},
            {"label": "Appeal deadline", "value": deadline.isoformat()},
            {"label": "Days left", "value": str(days_left)},
            {"label": "Required documents", "value": f"{req_done}/{req_total} ({pct}%)"},
            {"label": "All documents", "value": f"{done}/{len(docs)}"},
        ],
        "rows": rows + [{"name": step, "detail": "appeal outline", "status": "open", "value": 0} for step in outline],
        "actions": ["request_denial_letter", "attach_medical_report", "cite_contract",
                    "file_appeal", "complain_regulator"],
    }

def chart_svg(summary):
    rows = summary["rows"]
    h = 90 + len(rows) * 34
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 {h}">'
           f'<rect width="760" height="{h}" rx="24" fill="#0a0f16"/>',
           f'<text x="32" y="44" font-family="sans-serif" font-size="24" font-weight="bold" '
           f'fill="#eef4fb">ARA 1538 — {summary["headline"]}</text>']
    for i, r in enumerate(rows):
        y = 70 + i * 34
        out.append(f'<text x="32" y="{y + 16}" font-family="sans-serif" font-size="14" '
                   f'fill="#b9c9da">{r["name"][:38]}</text>')
        out.append(f'<rect x="330" y="{y}" width="{380 * r["value"]:.0f}" height="18" rx="9" fill="#4ade80"/>')
    out.append("</svg>")
    return "\n".join(out) + "\n"
