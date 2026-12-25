# Project explanation

## Purpose

The system helps an educator identify students who may benefit from an early check-in. It estimates a final score and separately estimates the chance of a score below 50. A staff member reviews the information and decides what support to offer.

## Architecture

1. Early term measures enter the dashboard form.
2. The application checks the input ranges and passes the values to the saved model.
3. The model standardizes inputs using the training means and scales.
4. Linear regression estimates the final score. Logistic regression estimates the probability of a score below 50.
5. The dashboard displays the score and review priority.

Training runs separately. The synthetic CSV is split into training and test records. Model coefficients are fitted on training data and evaluation metrics are computed on the held-out records.

## Example workflow

An educator enters attendance, early quiz and assignment averages, weekly study hours and a prior score. The dashboard returns an estimated score and review priority. The educator checks the records, asks the student about barriers and considers tutoring or a study plan. The student can explain circumstances the model cannot observe.

## Evaluation

The supplied test split has 160 records. At the 50% classification threshold, the model identifies 28 of 44 students whose final score is below 50. It also flags 11 of 116 students whose score is at least 50. Accuracy is 83.1%, precision is 71.8%, recall is 63.6%, and score mean absolute error is 6.69 points. These figures describe the synthetic test set only.

## Demonstration talking points

Explain which measurements are available at the time of prediction. Show how changing an input changes the estimate. Describe the review thresholds and the possibility of missed students. Finish by explaining why a real pilot needs independent validation, privacy protections and staff oversight.
