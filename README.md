# Customer Intelligence Platform

An end-to-end Data Science project that helps an e-commerce business understand customer behavior, predict churn, estimate Customer Lifetime Value (CLV), segment customers, and generate actionable business recommendations using Machine Learning and Explainable AI.

---

## 📊 Project Results

- Built a customer-level dataset by integrating 9 relational tables.
- Engineered 20+ business-driven features for customer behavior analysis.
- Compared 4 classification models for churn prediction.
- Compared 4 regression models for Customer Lifetime Value prediction.
- Segmented customers into actionable business groups using K-Means.
- Applied SHAP to explain model predictions.
- Designed a rule-based business decision engine for customer retention and ROI estimation.

## Business Problem

Acquiring new customers is significantly more expensive than retaining existing ones. Companies need to identify:

- Which customers are likely to churn?
- Which customers are most valuable?
- How much revenue can each customer generate?
- Which customers should receive retention offers?
- How can marketing maximize ROI?

This project builds a complete Customer Intelligence Platform to answer these business questions using transactional customer data.

---

## Dataset

**Dataset:** Olist Brazilian E-Commerce Dataset

The dataset contains information about:

- Customers
- Orders
- Order Items
- Products
- Payments
- Reviews
- Sellers
- Geolocation

The project transforms multiple relational tables into a customer-level analytical dataset for machine learning.

---

# Project Pipeline

```

Raw Olist Data
│
├── Customer Data
├── Orders
├── Payments
├── Reviews
├── Products
└── Sellers

↓

Data Integration

↓

Customer Master Dataset

↓

Feature Engineering

↓

Customer Segmentation

↓

Churn Prediction

↓

CLV Prediction

↓

Explainable AI (SHAP)

↓

Business Decision Engine

↓

ROI Analysis

```

---

# Features Engineered

The project creates business-oriented customer features including:

### RFM Features

- Recency
- Frequency
- Monetary

### Customer Behaviour

- Customer Tenure
- Purchase Frequency
- Average Order Value
- Average Basket Size
- Average Monthly Spend

### Purchase Behaviour

- Average Days Between Orders
- Purchase Regularity
- High Value Order Ratio
- Weekend Purchase Ratio

### Product Behaviour

- Category Diversity

### Delivery Behaviour

- Average Delivery Delay
- Late Delivery Ratio

### Payment Behaviour

- Average Installments

### Customer Intelligence

- Customer Value Score
- Churn Label

---

# Machine Learning Models

## Customer Segmentation

- K-Means Clustering
- Elbow Method
- Silhouette Score
- PCA Visualization

---

## Churn Prediction

Models compared:

- Logistic Regression
- Random Forest
- XGBoost
- LightGBM

Evaluation Metrics:

- Accuracy
- Precision
- Recall
- F1 Score
- ROC-AUC

---

## Customer Lifetime Value Prediction

Models compared:

- Linear Regression
- Random Forest Regressor
- XGBoost Regressor
- LightGBM Regressor

Evaluation Metrics:

- MAE
- RMSE
- R² Score

---

## Explainable AI

SHAP was used to explain model predictions through:

- Global Feature Importance
- Local Explanations
- Waterfall Plots
- Summary Plots

---

## Business Decision Engine

The platform converts predictions into business recommendations.

Example:

| Customer | Churn Risk | CLV | Recommendation |
|-----------|-----------:|----:|----------------|
| A | High | High | Immediate Retention |
| B | Low | High | VIP Loyalty Program |
| C | High | Low | Discount Campaign |
| D | Low | Low | No Action |

---

## ROI Analysis

Estimated:

- Retention Campaign Cost
- Expected Revenue Saved
- Campaign ROI
- Customer Prioritization

---

# Project Structure

```

Customer-Intelligence-Platform/
│
├── data/
│ ├── raw/
│ └── processed/
│
├── models/
│
├── notebooks/
│ ├── 01_Business_Problem.ipynb
│ ├── 02_Build_Master_Customer_Dataset.ipynb
│ ├── 03_Feature_Engineering.ipynb
│ ├── 04_Customer_Segmentation.ipynb
│ ├── 05_Churn_Prediction.ipynb
│ ├── 06_CLV_Prediction.ipynb
│ ├── 07_Explainable_AI_SHAP.ipynb
│ └── 08_Business_Decision_Engine_ROI.ipynb
│
├── src/
│
├── reports/
│
├── visualizations/
│
├── requirements.txt
└── README.md

```

---

# Tech Stack

### Programming

- Python

### Data Processing

- Pandas
- NumPy

### Machine Learning

- Scikit-learn
- XGBoost
- LightGBM

### Explainability

- SHAP

### Visualization

- Matplotlib
- Plotly

### Model Persistence

- Joblib

---

# Key Business Outcomes

✔ Identify customers likely to churn

✔ Predict Customer Lifetime Value

✔ Segment customers based on purchasing behavior

✔ Explain model predictions using SHAP

✔ Recommend personalized retention strategies

✔ Estimate marketing campaign ROI

---

# Future Improvements

- Survival Analysis for churn timing
- BG/NBD and Gamma-Gamma models for CLV
- Time-series forecasting for revenue
- Real-time prediction pipeline
- Customer recommendation system
- Marketing A/B testing framework

---

# Author

**Ishika Gupta**

GitHub: [Link](https://github.com/ishikagup26)

LinkedIn: [Link](https://www.linkedin.com/in/ishika-gupta-5a29b4289/)
