"""Run with python app.py, then open http://127.0.0.1:8000."""
import json
from html import escape
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import parse_qs
from model import ROOT, FEATURES, train, predict, risk_level

LABELS = {
    "attendance_pct": ("Attendance (%)", 100, 75),
    "quiz_avg": ("Early quiz average (0–100)", 100, 55),
    "assignment_avg": ("Early assignment average (0–100)", 100, 60),
    "study_hours": ("Study hours per week", 20, 5),
    "prior_score": ("Prior score (0–100)", 100, 55),
}


def page(values=None, result=None, error=None):
    values = values or {}
    fields = ""
    for key in FEATURES:
        label, limit, default = LABELS[key]
        value = escape(str(values.get(key, default)), quote=True)
        fields += f'<label>{label}<input name="{key}" type="number" min="0" max="{limit}" step="0.1" value="{value}" required></label>'
    panel = '<p class="muted">Enter early term observations to estimate the final score and the chance of scoring below 50.</p>'
    if result:
        score, risk = result
        level = risk_level(risk)
        panel = f'<div class="result {level.lower()}"><small>Estimated final score</small><strong>{score:.1f} / 100</strong><p>{risk:.1%} estimated chance of a score below 50</p><b>{level} priority for review</b><p class="muted">Discuss available support with the student and check the underlying records.</p></div>'
    if error:
        panel = f'<p class="error">{escape(error)}</p>'
    return f'''<!doctype html><html lang="en"><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Student performance dashboard</title><style>
*{{box-sizing:border-box}}body{{margin:0;background:#f1f5f9;color:#17263b;font:16px/1.5 system-ui,sans-serif}}
header{{background:#102b46;color:white;padding:28px max(6vw,24px)}}header small{{color:#8ddbd0;letter-spacing:.13em}}
h1{{font-size:clamp(26px,4vw,42px);line-height:1.15;margin:8px 0}}main{{max-width:1100px;margin:32px auto;padding:0 20px;display:grid;grid-template-columns:1fr 1fr;gap:22px}}
section{{background:white;border:1px solid #d8e1ea;border-radius:16px;padding:24px}}h2{{margin:0 0 14px;font-size:23px}}
label{{display:block;font-weight:600;margin:12px 0}}input{{display:block;width:100%;padding:10px;border:1px solid #adbdce;border-radius:8px;font:inherit;margin-top:4px}}
button{{background:#08796f;color:white;border:0;border-radius:8px;padding:12px 20px;font:inherit;font-weight:700;cursor:pointer;width:100%}}
.muted,footer{{color:#526477}}.result{{padding:20px;border-radius:12px;background:#e5f6ee;border-left:5px solid #198354}}
.result.medium{{background:#fff3d9;border-color:#a76b00}}.result.high{{background:#ffe9e6;border-color:#b93c32}}
strong{{display:block;font-size:32px}}.error{{color:#a62920}}footer{{max-width:1100px;margin:0 auto;padding:0 20px 24px}}
@media(max-width:720px){{main{{grid-template-columns:1fr}}}}</style>
<header><small>EDUCATION ANALYTICS · DEMO</small><h1>Student performance dashboard</h1></header>
<main><section><h2>Early term inputs</h2><form method="post">{fields}<button type="submit">Estimate performance</button></form></section>
<section><h2>Review summary</h2>{panel}<hr><p class="muted">Priority thresholds are 30% and 60%. Predictions use a model trained on synthetic records and require human review.</p></section></main>
<footer>Educational prototype · No student records are stored by this dashboard.</footer></html>'''


class Handler(BaseHTTPRequestHandler):
    model = None

    def respond(self, content):
        body = content.encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        self.respond(page())

    def do_POST(self):
        values = {}
        try:
            length = int(self.headers.get("Content-Length", "0"))
            if not 0 < length <= 4096:
                raise ValueError("Please submit valid inputs.")
            data = parse_qs(self.rfile.read(length).decode("utf-8"))
            values = {k: data[k][0] for k in FEATURES}
            row = {k: float(values[k]) for k in FEATURES}
            if any(not 0 <= row[k] <= LABELS[k][1] for k in FEATURES):
                raise ValueError("Values must be within the displayed ranges.")
            self.respond(page(values, predict(self.model, row)))
        except (ValueError, KeyError, UnicodeError):
            self.respond(page(values, error="Enter a number within the displayed range for every field."))


if __name__ == "__main__":
    path = ROOT / "model.json"
    Handler.model = json.loads(path.read_text(encoding="utf-8")) if path.exists() else train()[0]
    print("Dashboard: http://127.0.0.1:8000  (Ctrl+C to stop)")
    HTTPServer(("127.0.0.1", 8000), Handler).serve_forever()
