
import json
from pathlib import Path

import streamlit as st

from model import FEATURES, ROOT, train, predict, risk_level


# ---------------- PAGE CONFIG ----------------

st.set_page_config(
    page_title="Student Performance Early Warning",
    page_icon="🎓",
    layout="wide"
)

st.title("🎓 Student Performance Early Warning System")

st.markdown(
    "An AI-powered educational prototype to estimate student "
    "performance and identify students who may need additional support."
)

st.divider()


# ---------------- LOAD MODEL ----------------

@st.cache_resource
def load_model():
    model_path = ROOT / "model.json"

    if model_path.exists():
        with open(model_path, "r", encoding="utf-8") as file:
            return json.load(file)

    model, _ = train()
    return model


model = load_model()


# ---------------- INPUT SECTION ----------------

st.subheader("Enter Early-Term Student Information")

st.write(
    "Provide the student's early academic observations "
    "to estimate their final performance."
)

with st.form("student_prediction_form"):

    col1, col2 = st.columns(2)

    with col1:
        attendance = st.number_input(
            "Attendance (%)",
            min_value=0.0,
            max_value=100.0,
            value=75.0,
            step=0.1
        )

        quiz = st.number_input(
            "Early Quiz Average (0–100)",
            min_value=0.0,
            max_value=100.0,
            value=55.0,
            step=0.1
        )

        assignment = st.number_input(
            "Early Assignment Average (0–100)",
            min_value=0.0,
            max_value=100.0,
            value=60.0,
            step=0.1
        )

    with col2:
        study_hours = st.number_input(
            "Study Hours per Week",
            min_value=0.0,
            max_value=20.0,
            value=5.0,
            step=0.1
        )

        prior_score = st.number_input(
            "Prior Score (0–100)",
            min_value=0.0,
            max_value=100.0,
            value=55.0,
            step=0.1
        )

    submitted = st.form_submit_button(
        "Estimate Student Performance",
        use_container_width=True
    )


# ---------------- PREDICTION ----------------

if submitted:

    student_data = {
        "attendance_pct": attendance,
        "quiz_avg": quiz,
        "assignment_avg": assignment,
        "study_hours": study_hours,
        "prior_score": prior_score
    }

    try:
        predicted_score, risk_probability = predict(
            model,
            student_data
        )

        priority = risk_level(risk_probability)

        st.divider()
        st.subheader("Student Performance Prediction")

        score_col, risk_col, priority_col = st.columns(3)

        with score_col:
            st.metric(
                "Estimated Final Score",
                f"{predicted_score:.1f} / 100"
            )

        with risk_col:
            st.metric(
                "Risk Probability",
                f"{risk_probability:.1%}"
            )

        with priority_col:
            st.metric(
                "Review Priority",
                priority
            )

        st.write("Probability of scoring below 50")
        st.progress(float(risk_probability))

        if priority == "High":
            st.error(
                "High priority: Consider reviewing the student's "
                "learning needs and available support."
            )

        elif priority == "Medium":
            st.warning(
                "Medium priority: Monitor progress and consider "
                "additional academic support."
            )

        else:
            st.success(
                "Low priority: Continue monitoring the student's "
                "academic progress."
            )

        st.info(
            "Discuss available support with the student and "
            "verify the underlying academic records."
        )

    except Exception as error:
        st.error(f"Prediction error: {error}")


# ---------------- MODEL METRICS ----------------

st.divider()
st.subheader("Model Evaluation")

metrics_path = ROOT / "metrics.json"

if metrics_path.exists():

    with open(metrics_path, "r", encoding="utf-8") as file:
        metrics = json.load(file)

    metric_cols = st.columns(4)

    metric_cols[0].metric(
        "Accuracy",
        f"{metrics['accuracy']:.1%}"
    )

    metric_cols[1].metric(
        "Precision",
        f"{metrics['precision']:.1%}"
    )

    metric_cols[2].metric(
        "Recall",
        f"{metrics['recall']:.1%}"
    )

    metric_cols[3].metric(
        "Mean Absolute Error",
        f"{metrics['mae']:.2f}"
    )


# ---------------- RESPONSIBLE USE ----------------

st.divider()

st.subheader("⚠️ Responsible Use & Limitations")

st.warning(
    """
    - This is an educational prototype using entirely synthetic data.
    - Predictions are estimates, not confirmed academic outcomes.
    - The model has not been validated on real students.
    - Predictions should support conversations and academic assistance,
      not punishments or consequential decisions.
    - Verify student records and allow students to correct inaccuracies.
    - This dashboard does not save submitted student information.
    """
)

st.caption(
    "Student Performance Early Warning System | Educational Demo"
)
