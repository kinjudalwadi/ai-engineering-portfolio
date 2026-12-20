# Credit Card Fraud Detection using Machine Learning

## Project Overview

This project uses Machine Learning to identify potentially fraudulent credit card transactions using Logistic Regression.

The main objective is to detect fraudulent transactions in a highly imbalanced dataset while evaluating the trade-off between Precision and Recall.

## Dataset

- **Dataset:** Credit Card Fraud Detection
- **Records:** 284,807 transactions
- **Features:** 30
- **Genuine Transactions:** 284,315
- **Fraud Transactions:** 492
- **Target Variable:** Class
  - 0 = Genuine Transaction
  - 1 = Fraudulent Transaction

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Google Colab

## Project Workflow

1. Imported required Python libraries.
2. Loaded the credit card fraud dataset.
3. Performed Exploratory Data Analysis (EDA).
4. Checked missing values and duplicate records.
5. Analyzed class distribution.
6. Separated input features and target variable.
7. Split data into training and testing sets (80:20).
8. Applied feature scaling to Time and Amount.
9. Trained a Logistic Regression model.
10. Generated fraud predictions.
11. Evaluated model performance.
12. Analyzed the confusion matrix.
13. Experimented with different classification thresholds.

## Handling Imbalanced Data

The dataset is highly imbalanced, with fraudulent transactions representing approximately 0.173% of all transactions.

To address this challenge, Logistic Regression was trained using:

`class_weight="balanced"`

This gives greater importance to the minority fraud class during model training.

## Model Performance

### Default Threshold (0.5)

| Evaluation Metric | Score |
|---|---:|
| Accuracy | 97.55% |
| Precision | 6.10% |
| Recall | 91.84% |
| F1 Score | 11.44% |
| ROC-AUC | 97.22% |

### Confusion Matrix

| | Predicted Genuine | Predicted Fraud |
|---|---:|---:|
| Actual Genuine | 55,478 | 1,386 |
| Actual Fraud | 8 | 90 |

The model detected 90 out of 98 fraudulent transactions.

## Threshold Comparison

| Threshold | Precision | Recall | F1 Score |
|---|---:|---:|---:|
| 0.3 | 2.73% | 91.84% | 5.30% |
| 0.5 | 6.10% | 91.84% | 11.44% |
| 0.7 | 12.14% | 90.82% | 21.42% |

Threshold 0.7 achieved the highest F1 score among the three tested thresholds.

## Key Business Insights

- Fraud transactions represent only 0.173% of the dataset.
- Class imbalance is a major challenge in fraud detection.
- The model achieved 91.84% fraud detection Recall at the default threshold.
- High Recall comes with a large number of false positives.
- Threshold tuning helps balance fraud detection and false alarms.
- Precision needs further improvement before real-world deployment.

## Limitations

- The model generates a high number of false positives.
- Only Logistic Regression was evaluated.
- Further experimentation is required to improve Precision.
- The model is an educational prototype, not a production-ready banking fraud detection system.

## Future Improvements

- Implement Random Forest Classification.
- Experiment with other classification algorithms.
- Explore advanced imbalanced-data techniques.
- Perform hyperparameter tuning.
- Optimize the classification threshold based on business costs.

## Conclusion

This project demonstrates how Machine Learning can help detect fraudulent credit card transactions using an imbalanced dataset.

It also provides practical experience with classification, class imbalance, model evaluation, confusion matrices, and threshold optimization.

## Project Structure

```text
04-credit-card-fraud-detection/
│
├── Credit_Card_Fraud_Detection.ipynb
└── README.md
```

## Author

AI Engineering Portfolio – Machine Learning Project 04
