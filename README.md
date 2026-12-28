# 🎓 AI-Based Student Performance Prediction & Early Warning System

### An Intelligent Machine Learning Application for Early Academic Risk Detection

[![Python](https://img.shields.io/badge/Python-3.10%2B-blue)](https://www.python.org/)
[![Machine Learning](https://img.shields.io/badge/Machine%20Learning-Regression-orange)](https://scikit-learn.org/)
[![Status](https://img.shields.io/badge/Project-Completed-success)]()
[![Deployment](https://img.shields.io/badge/Deployment-Live-brightgreen)]()

## 🌐 Live Demo

**Try the application here:**

https://student-performance-early-warning1.streamlit.app/

---

## 📌 Project Overview

The **AI-Based Student Performance Prediction and Early Warning System** is a machine learning project designed to predict students' academic performance and identify students who may be at risk of scoring below 50 in their final assessment.

The system analyzes early academic indicators such as attendance, quiz performance, assignment scores, weekly study hours, and previous academic performance.

Using two machine learning models, the application:

- Predicts the estimated final examination score.
- Calculates the probability of scoring below 50.
- Classifies students into Low, Medium, and High priority categories.
- Helps educators identify students who may need additional academic support.

The main objective is to support early intervention rather than waiting until final examination results are announced.

## 🎯 Project Objectives

- Predict students' final academic scores using machine learning.
- Identify students who may be academically at risk.
- Build an early warning mechanism for academic support.
- Apply regression techniques to real-world educational problems.
- Develop an interactive web-based prediction dashboard.
- Evaluate model performance using standard evaluation metrics.

## ❗ Problem Statement

In traditional educational systems, students' academic difficulties are often identified after final examinations.

This makes it difficult for teachers and institutions to provide timely support.

This project addresses the problem by using early academic indicators to estimate future performance and identify potential academic risks.

It provides educators with an additional decision-support tool to help students improve their academic performance.

## 💡 Proposed Solution

The proposed system uses historical synthetic student records to train two machine learning models.

**Model 1 – Linear Regression**

Predicts the estimated final examination score between 0 and 100.

**Model 2 – Logistic Regression**

Calculates the probability that a student's final score will be below 50.

Based on the predicted risk probability, the system assigns a priority level.

| Risk Probability | Priority Level |
|---|---|
| Below 30% | Low |
| 30% – Below 60% | Medium |
| 60% or Above | High |

These thresholds are illustrative and intended for demonstration purposes.

## ⚙️ Key Features

- AI-based student performance prediction.
- Early academic risk identification.
- Final score estimation.
- Below-50 score probability calculation.
- Automatic risk categorization.
- Input validation.
- Interactive prediction dashboard.
- Separate model training and prediction processes.
- Reproducible synthetic dataset generation.
- Model evaluation and performance metrics.

## 📊 Input Features

The system uses five important academic indicators.

| Feature | Description | Range |
|---|---|---|
| Attendance Percentage | Student attendance | 0–100 |
| Quiz Average | Early quiz performance | 0–100 |
| Assignment Average | Early assignment performance | 0–100 |
| Study Hours | Weekly study hours | 0–20 |
| Previous Score | Previous academic score | 0–100 |

**Target Variable:** `final_score`

The final score is used during model training and evaluation, not as a prediction input.

## 🧠 Machine Learning Models

### 1. Linear Regression

Used to estimate the student's final examination score.

The model learns relationships between early academic indicators and the final score.

Predictions are restricted to the range of 0–100.

### 2. Logistic Regression

Used to estimate the probability of a student scoring below 50.

The output is converted into a probability between 0 and 1.

This probability is then used to determine the student's review priority.

### Model Training Methodology

- Synthetic data generation.
- Data preprocessing.
- Feature standardization.
- 80% training data.
- 20% testing data.
- Model training using gradient descent.
- Performance evaluation.
- Saving trained model parameters in JSON format.

The implementation uses 800 training iterations and a learning rate of 0.08.

## 🏗️ System Architecture

```text
          Student Academic Data
                    |
                    v
             Input Features
                    |
                    v
             Data Validation
                    |
                    v
           Feature Standardization
                    |
             +------+------+
             |             |
             v             v
       Linear Regression  Logistic Regression
             |             |
             v             v
       Final Score       Risk Probability
        Prediction         Prediction
             |             |
             +------+------+
                    |
                    v
             Risk Classification
                    |
          +---------+---------+
          |         |         |
          v         v         v
         Low      Medium     High
                    |
                    v
            Prediction Dashboard
                    |
                    v
           Academic Support Review
```

## 📈 Model Performance & Evaluation

The models were evaluated on a separate test dataset containing 160 synthetic student records.

### Performance Results

| Evaluation Metric | Result |
|---|---:|
| Accuracy | 83.1% |
| Precision | 71.8% |
| Recall | 63.6% |
| Mean Absolute Error (MAE) | 6.69 |

### Confusion Matrix

| Actual / Predicted | At Risk | Not at Risk |
|---|---:|---:|
| Actually At Risk | 28 | 16 |
| Actually Not at Risk | 11 | 105 |

### Performance Interpretation

- **Accuracy (83.1%):** Overall proportion of correct classifications.
- **Precision (71.8%):** Proportion of flagged records that were actually below 50.
- **Recall (63.6%):** Proportion of below-50 records correctly identified.
- **MAE (6.69):** Average absolute prediction error in final-score points.

**Note:** These results are based entirely on synthetic data and do not demonstrate validated performance on real students.

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Machine Learning | Academic prediction |
| Linear Regression | Final score estimation |
| Logistic Regression | Academic risk prediction |
| JSON | Model parameter storage |
| CSV | Synthetic dataset storage |
| HTML | Dashboard interface |
| Streamlit Cloud | Hosted application deployment |

## 📂 Project Structure

```text
Student-Performance-Early-Warning/
│
├── app.py
│
├── model.py
│
├── model.json
│
├── metrics.json
│
├── students.csv
│
├── test_model.py
│
├── EXPLANATION.md
│
├── Project_Report.docx
│
├── Project_Presentation.pptx
│
└── README.md
```

### File Descriptions

| File | Description |
|---|---|
| `app.py` | Main application and prediction dashboard |
| `model.py` | Data generation, model training and evaluation |
| `model.json` | Saved model coefficients and scaling parameters |
| `metrics.json` | Model evaluation results |
| `students.csv` | Synthetic student dataset containing 800 records |
| `test_model.py` | Unit tests |
| `EXPLANATION.md` | Project architecture and explanation |
| `Project_Report.docx` | Detailed project report |
| `Project_Presentation.pptx` | Project presentation |
| `README.md` | Project documentation |

## 🚀 Installation and Setup

### Step 1: Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/YOUR_REPOSITORY_NAME.git
```

### Step 2: Open the Project Folder

```bash
cd Student-Performance-Early-Warning
```

### Step 3: Check Python Installation

Python 3.10 or above is recommended.

```bash
python --version
```

### Step 4: Run the Application Locally

```bash
python app.py
```

Open the local dashboard:

```text
http://127.0.0.1:8000
```

### Step 5: Retrain the Models

```bash
python model.py
```

### Step 6: Run Unit Tests

```bash
python -m unittest -v
```

**Note:** The supplied local Python implementation uses built-in Python modules and does not require third-party packages. Follow the actual deployed application's entry-point instructions if its Streamlit version differs.

## 🔄 Project Workflow

1. Generate synthetic student records.
2. Prepare and validate academic features.
3. Split the dataset into training and testing sets.
4. Standardize input features.
5. Train Linear Regression and Logistic Regression models.
6. Evaluate predictions using performance metrics.
7. Save trained model parameters.
8. Accept student academic inputs through the dashboard.
9. Predict final score and academic risk.
10. Display the priority level for educator review.

## 🔐 Responsible Use & Limitations

- The current project uses synthetic student data.
- Predictions are estimates, not guaranteed academic outcomes.
- Model probabilities have not been calibrated on real-world student records.
- The application does not save submitted student records.
- Real-world implementation requires privacy protection and appropriate access controls.
- Model performance and fairness should be evaluated using real, independently validated datasets.
- Human educators must review predictions before deciding what support a student needs.

The system is designed as an educational decision-support prototype, not as an automated student evaluation or disciplinary system.

## 🔮 Future Enhancements

- Integration with real-time student databases.
- Power BI analytics dashboard.
- Student-wise performance tracking.
- Automated academic progress reports.
- Email notifications for high-priority cases.
- More advanced machine learning models.
- Explainable AI using SHAP.
- Model monitoring and retraining.
- Role-based access for teachers and administrators.

## 🎓 Learning Outcomes

Through this project, the following concepts were implemented and demonstrated:

- Python programming.
- Machine Learning fundamentals.
- Regression algorithms.
- Synthetic dataset generation.
- Feature engineering and standardization.
- Model training and evaluation.
- Prediction probability.
- Confusion matrix.
- Web application development.
- Application deployment.
- Responsible AI principles.

## 👨‍💻 Author

**Aditya Vishwakarma**

Machine Learning | Python | SQL | Power BI | Data Analytics

## ⭐ Support

If you find this project useful, consider giving this repository a ⭐ on GitHub.

Contributions, suggestions, and feedback are welcome!

---

**Built with Python and Machine Learning | AI-Based Student Performance Prediction & Early Warning System**
