# Customer Segmentation Using K-Means Clustering

## Project Overview
This project uses Unsupervised Machine Learning to segment customers based on their annual income and spending behaviour.

The goal is to help businesses understand different customer groups and create targeted marketing strategies.

## Business Problem
Businesses have customers with different purchasing behaviours. Treating all customers the same may result in ineffective marketing campaigns.

Customer segmentation helps identify groups with similar characteristics and enables personalized marketing.

## Dataset
- Dataset: Mall Customers Dataset
- Total Records: 200
- Total Features: 5
- Selected Features:
  - Annual Income (k$)
  - Spending Score (1-100)

## Technologies Used
- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Google Colab

## Machine Learning Workflow
1. Dataset loading
2. Data exploration
3. Missing value and duplicate checks
4. Feature selection
5. Feature scaling using StandardScaler
6. Optimal cluster selection using Elbow Method
7. K-Means clustering
8. Customer segmentation visualization
9. Cluster analysis
10. Model evaluation using Silhouette Score

## Algorithm
K-Means Clustering

Number of Clusters: 5

## Customer Segments

| Cluster | Customer Segment |
|---|---|
| 0 | Average Customers |
| 1 | Premium Customers |
| 2 | Young Low-Income Spenders |
| 3 | Careful High-Income Customers |
| 4 | Low-Income Low-Spenders |

## Model Evaluation
- Silhouette Score: 0.555
- Number of Clusters: 5

The score indicates reasonable separation between customer clusters.

## Business Impact
The customer segments can help businesses:
- Create targeted marketing campaigns.
- Offer personalized promotions.
- Improve customer engagement.
- Identify premium customer groups.
- Develop customer-specific strategies.

## Future Improvements
- Include customer age and gender in additional clustering experiments.
- Compare different clustering algorithms.
- Experiment with different numbers of clusters.
- Build an interactive customer segmentation dashboard.

## Project Status
Completed – Unsupervised Machine Learning prototype.

## Dataset Source
Mall Customers Dataset (public GitHub CSV).

---

**Note:** This is an educational ML prototype and has not been deployed in a production environment.
