# House Price Prediction using Linear Regression

## Project Overview
This project uses Machine Learning to predict median house values in California using Linear Regression.

The model learns patterns from housing-related features such as median income, house age, average rooms, population, and geographical location.

## Dataset
- **Source:** Scikit-learn California Housing Dataset
- **Total Records:** 20,640
- **Input Features:** 8
- **Target Variable:** MedHouseVal
- **Target Unit:** $100,000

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
2. Loaded the California Housing dataset.
3. Performed Exploratory Data Analysis (EDA).
4. Checked missing values and duplicate records.
5. Selected input features and target variable.
6. Split data into training and testing sets (80:20).
7. Trained a Linear Regression model.
8. Generated house price predictions.
9. Evaluated model performance.
10. Analyzed feature coefficients.
11. Derived business insights.

## Model Performance

| Evaluation Metric | Score |
|---|---:|
| MAE | 0.533 |
| MSE | 0.556 |
| RMSE | 0.746 |
| R² Score | 0.576 |

The model explains approximately 57.6% of the variation in median house values.

## Key Insights
- Median income has a positive relationship with median house values.
- Geographic location influences housing prices.
- Linear Regression provides a useful baseline for house price prediction.
- Advanced algorithms may improve prediction performance.

## Limitations
- Dataset represents California census block groups, not individual property listings.
- Target values are capped at approximately $500,000.
- This project is an educational Machine Learning prototype, not a production-ready property valuation system.

## Project Structure
```text
03-house-price-prediction/
│
├── House_Price_Prediction.ipynb
└── README.md
```

## Future Improvements
- Implement Random Forest Regression.
- Compare Linear Regression with other regression algorithms.
- Perform hyperparameter tuning.
- Improve prediction performance.

## Author
AI Engineering Portfolio – Machine Learning Project 03
