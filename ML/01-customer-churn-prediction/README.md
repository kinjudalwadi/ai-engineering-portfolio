# Customer Churn Prediction Using Machine Learning

## Project Overview
This project predicts whether a telecom customer is likely to leave the company using Machine Learning.

The goal is to help telecom businesses identify customers at risk of churn and take proactive retention measures.

## Business Problem
Customer churn directly impacts business revenue. By predicting potential churn customers, companies can plan targeted retention campaigns and improve customer retention.

## Dataset
- Dataset: IBM Telco Customer Churn
- Total Records: 7,043
- Original Features: 21
- Target Variable: Churn (Yes/No)

## Technologies Used
- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Google Colab

## Machine Learning Workflow
1. Data loading and exploration
2. Data cleaning and preprocessing
3. Handling missing values
4. Exploratory Data Analysis (EDA)
5. Categorical feature encoding
6. Train-test split
7. Feature scaling
8. Logistic Regression model training
9. Class imbalance handling using `class_weight="balanced"`
10. Model evaluation and comparison
11. Customer churn prediction

## Model Performance

| Model | Accuracy | Churn Recall | Churn F1 Score |
|---|---:|---:|---:|
| Original Logistic Regression | 80.7% | 56.7% | 60.9% |
| Balanced Logistic Regression | 73.9% | 78.1% | 61.3% |

## Key Findings
- The original model achieved higher overall accuracy.
- The balanced model improved churn recall from 56.7% to 78.1%.
- Handling class imbalance helped identify more potential churn customers.
- Model selection depends on business priorities and the cost of incorrect predictions.

## Business Impact
The model can help telecom companies identify customers who may leave and prioritize retention campaigns.

## Limitations and Future Improvements
- Experiment with Random Forest and other classification algorithms.
- Perform threshold optimization.
- Evaluate ROC-AUC and precision-recall curves.
- Build a reusable prediction pipeline.
- Deploy the model using Flask or FastAPI.

## Project Status
Completed – Machine Learning prototype.

## Dataset Source
[IBM Telco Customer Churn Dataset](https://raw.githubusercontent.com/IBM/telco-customer-churn-on-icp4d/master/data/Telco-Customer-Churn.csv)

---

**Note:** This is an educational ML prototype and has not been deployed in a production environment.
