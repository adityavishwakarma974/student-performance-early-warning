# Student performance prediction and early warning

This educational prototype estimates a final score and the probability that it will fall below 50/100. It uses only synthetic data and runs with Python 3.10 or newer. No third-party packages are required.

## Run

1. Extract the project folder and open a terminal in it.
2. Run `python app.py` (on some systems use `python3 app.py).
3. Open http://127.0.0.1:8000 in a browser. Enter early term values and select **Estimate performance**.
4. Stop the server with Ctrl+C.

To retrain, run `python model.py`. To run the unit tests, run `python -m unittest -v`.

## Files

- `app.py` serves the local dashboard and validates numeric inputs.
- `model.py` generates synthetic data, fits the models and evaluates predictions.
- `students.csv` contains 800 synthetic records.
- `model.json` contains fitted coefficients and training-set scaling parameters.
- `metrics.json` records held-out test results.
- `test_model.py` contains unit tests.
- `EXPLANATION.md` explains the architecture and workflow.

## Data contract

Each row represents one synthetic student. The five inputs must be available before the final assessment. Attendance is a percentage, quiz and assignment averages and prior score are on a 0–100 scale, and study hours are weekly hours (0–20 in this demo). `final_score` is the training target on a 0–100 scale. `student_id` is a synthetic identifier and is excluded from the model.

The generator uses a shared preparation variable, noisy early measures and a noisy final-score formula. The fixed seed makes the example reproducible. To regenerate the supplied dataset, run `python -c "from model import generate_data; generate_data()"`, then retrain.

## Model and decisions

The score model uses linear regression with predictions clipped to 0–100. The warning model uses logistic regression to estimate the probability of a final score below 50. Both use standardized inputs fitted on the training split. A deterministic random split assigns 80% of records to training and 20% to testing.

The dashboard assigns low priority below 30%, medium priority from 30% to below 60%, and high priority at 60% or above. These are illustrative thresholds. The reported classification metrics use a separate 50% threshold. The model is not calibrated or validated on real students.

## Limits and responsible use

The dashboard does not save submissions. Its local server is intended for demonstrations. The supplied data and results are entirely synthetic. Before any real deployment, establish a lawful data process, restrict access, check data quality and evaluate performance and fairness across relevant groups and later cohorts. Review calibration and select thresholds with staff based on support capacity. Use predictions to offer supportive conversations and allow students to correct records. Never use a prediction alone for a consequential decision.
