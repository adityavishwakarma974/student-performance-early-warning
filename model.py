"""Small dependency-free models for an educational early warning demo."""
import csv
import json
import math
import random
from pathlib import Path

ROOT = Path(__file__).resolve().parent
FEATURES = ("attendance_pct", "quiz_avg", "assignment_avg", "study_hours", "prior_score")
FIELDS = ("student_id", *FEATURES, "final_score")


def generate_data(path=ROOT / "students.csv", n=800, seed=42):
    rng = random.Random(seed)
    clip = lambda x, lo, hi: max(lo, min(hi, x))
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS)
        writer.writeheader()
        for i in range(n):
            preparation = rng.gauss(0, 1)
            attendance = round(clip(78 + 13 * preparation + rng.gauss(0, 10), 0, 100), 1)
            quiz = round(clip(65 + 16 * preparation + rng.gauss(0, 12), 0, 100), 1)
            assignment = round(clip(69 + 14 * preparation + rng.gauss(0, 11), 0, 100), 1)
            hours = round(clip(7 + 2 * preparation + rng.gauss(0, 2), 0, 20), 1)
            prior = round(clip(64 + 15 * preparation + rng.gauss(0, 13), 0, 100), 1)
            final = round(clip(0.12 * attendance + 0.25 * quiz + 0.24 * assignment
                               + 0.65 * hours + 0.25 * prior - 4
                               + rng.gauss(0, 9), 0, 100), 1)
            writer.writerow(dict(zip(FIELDS, (f"S{i+1:04d}", attendance, quiz, assignment,
                                               hours, prior, final))))


def read_data(path=ROOT / "students.csv"):
    with open(path, newline="", encoding="utf-8") as f:
        return [{**row, **{k: float(row[k]) for k in (*FEATURES, "final_score")}}
                for row in csv.DictReader(f)]


def sigmoid(z):
    return 1 / (1 + math.exp(-max(-35, min(35, z))))


def fit(rows, epochs=800, rate=0.08):
    means = [sum(r[k] for r in rows) / len(rows) for k in FEATURES]
    scales = [math.sqrt(sum((r[k] - m)**2 for r in rows) / len(rows)) or 1
              for k, m in zip(FEATURES, means)]
    xs = [[1.0] + [(r[k] - m) / s for k, m, s in zip(FEATURES, means, scales)]
          for r in rows]
    ys = [int(r["final_score"] < 50) for r in rows]
    scores = [r["final_score"] / 100 for r in rows]
    logistic = [0.0] * (len(FEATURES) + 1)
    linear = [0.0] * len(logistic)
    for _ in range(epochs):
        gl = [0.0] * len(linear)
        gs = [0.0] * len(linear)
        for x, y, score in zip(xs, ys, scores):
            p = sigmoid(sum(a*b for a, b in zip(logistic, x)))
            pred = sum(a*b for a, b in zip(linear, x))
            for j, v in enumerate(x):
                gl[j] += (p-y)*v
                gs[j] += (pred-score)*v
        for j in range(len(linear)):
            logistic[j] -= rate * (gl[j]/len(rows) + (0.001*logistic[j] if j else 0))
            linear[j] -= rate * gs[j]/len(rows)
    return dict(means=means, scales=scales, logistic=logistic, linear=linear)


def predict(model, row):
    x = [1.0] + [(row[k]-m)/s for k, m, s in zip(FEATURES, model["means"], model["scales"])]
    risk = sigmoid(sum(a*b for a, b in zip(model["logistic"], x)))
    score = max(0, min(100, 100 * sum(a*b for a, b in zip(model["linear"], x))))
    return score, risk


def risk_level(probability):
    return "High" if probability >= 0.60 else "Medium" if probability >= 0.30 else "Low"


def evaluate(model, rows):
    pairs = [(r["final_score"], *predict(model, r)) for r in rows]
    tp = sum(y < 50 and p >= 0.5 for y, _, p in pairs)
    fp = sum(y >= 50 and p >= 0.5 for y, _, p in pairs)
    fn = sum(y < 50 and p < 0.5 for y, _, p in pairs)
    tn = len(pairs)-tp-fp-fn
    return dict(n=len(pairs), tp=tp, fp=fp, fn=fn, tn=tn,
                accuracy=(tp+tn)/len(pairs), precision=tp/(tp+fp) if tp+fp else 0,
                recall=tp/(tp+fn) if tp+fn else 0,
                mae=sum(abs(y-s) for y, s, _ in pairs)/len(pairs))


def train():
    if not (ROOT / "students.csv").exists():
        generate_data()
    rows = read_data()
    random.Random(17).shuffle(rows)
    split = int(len(rows)*0.8)
    model = fit(rows[:split])
    metrics = evaluate(model, rows[split:])
    (ROOT / "model.json").write_text(json.dumps(model, indent=2), encoding="utf-8")
    (ROOT / "metrics.json").write_text(json.dumps(metrics, indent=2), encoding="utf-8")
    return model, metrics


if __name__ == "__main__":
    _, metrics = train()
    print(json.dumps(metrics, indent=2))
