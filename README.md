# Customer Churn Prediction – Churn Intelligence

An end-to-end Machine Learning project that predicts whether a telecom customer is likely to discontinue their services based on customer demographics, subscription details, service usage, and billing information.

The project combines machine learning with an interactive web dashboard to demonstrate how predictive analytics can support customer retention decisions.

## Live Demo

🌐🌏**Explore the application:** [Churn Intelligence](https://customerchurnprediction-gold.vercel.app/)

The application allows users to enter customer information and receive a churn prediction along with a model-estimated churn probability through an interactive dashboard.

## Project Objectives

- Understand the factors influencing customer churn.
- Build and evaluate multiple machine learning classification models.
- Handle class imbalance to improve minority-class prediction.
- Optimize model performance through hyperparameter tuning.
- Optimize the classification decision threshold.
- Develop and deploy an interactive prediction application.

## Dataset

The project uses the IBM Telco Customer Churn dataset, containing 7,043 customer records and 21 original columns.

The dataset includes:

- Customer demographics
- Customer tenure
- Monthly and total charges
- Contract and payment information
- Internet and telephone services
- Technical support and security services
- Customer churn status

The target variable is `Churn`, which represents whether a customer discontinued their services.

## Machine Learning Workflow

1. **Data Understanding** – Examined dataset structure, feature types, missing values, and target distribution.
2. **Data Cleaning** – Handled missing values and corrected inconsistent data types.
3. **Exploratory Data Analysis** – Explored customer characteristics and their relationship with churn.
4. **Feature Engineering** – Created a new feature called `TotalServices` to represent customer service usage.
5. **Data Preprocessing** – Applied StandardScaler, OneHotEncoder, and ColumnTransformer.
6. **Model Training** – Trained and compared multiple classification algorithms.
7. **Model Evaluation** – Evaluated models using classification metrics and stratified cross-validation.
8. **Hyperparameter Tuning** – Optimized selected machine learning models.
9. **Threshold Optimization** – Adjusted the classification threshold using out-of-fold training predictions.
10. **Deployment** – Integrated the trained model with Flask and deployed the web application on Vercel.

## Final Model

After comparing multiple classification algorithms and optimizing model performance, Tuned Logistic Regression was selected as the final model.

| Evaluation Metric | Performance |
|---|---:|
| Accuracy | 75.51% |
| Precision | 52.71% |
| Recall | 75.40% |
| F1-Score | 62.05% |
| Decision Threshold | 0.55 |

The model prioritizes identifying customers who may churn rather than focusing solely on overall accuracy.

In customer retention, recall is particularly important because failing to identify a potentially departing customer could result in a missed retention opportunity.

## Application Features

- Interactive customer information form
- Real-time prediction from the trained ML model
- Dynamic churn probability indicator
- Churn and non-churn classification
- Automatic service consistency handling
- Model performance dashboard
- Responsive dark-themed user interface
- Flask-based prediction API

## Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Data Analysis | NumPy, Pandas |
| Data Visualization | Matplotlib, Seaborn |
| Machine Learning | Scikit-learn |
| Model Serialization | Joblib |
| Backend | Flask |
| Frontend | HTML, CSS, JavaScript |
| Development Environment | VS Code, Jupyter Notebook |
| Version Control | Git, GitHub |
| Deployment | Vercel |

## System Architecture

Customer Input → Web Dashboard → Flask API → Data Preprocessing → Trained ML Model → Threshold-Based Classification → Prediction Dashboard

## Key Learning Outcomes

This project helped me understand the complete lifecycle of a machine learning application, beyond simply training a model.

Through this project, I gained practical experience in:

- Data cleaning and preprocessing
- Feature engineering
- Classification algorithms
- Machine learning pipelines
- Class imbalance handling
- Cross-validation
- Hyperparameter tuning
- Threshold optimization
- Model evaluation and selection
- Model serialization
- Backend API development
- Frontend and backend integration
- Cloud deployment

One of my biggest takeaways was understanding that higher accuracy does not necessarily mean a better model. Model selection should depend on the nature of the problem, the evaluation metrics, and the intended business objective.

## Future Improvements

- Integrate SHAP for explainable AI.
- Add bulk customer prediction through CSV uploads.
- Introduce customer retention recommendations.
- Develop customer analytics and visualization dashboards.
- Evaluate probability calibration.
- Implement automated model monitoring and retraining.

## Author

**Ajay Sai**

B.Tech – Artificial Intelligence and Data Science

Passionate about Machine Learning, Deep Learning, Data Science, and building practical AI-powered applications.

**GitHub:** [ajaysai30](https://github.com/ajaysai30)

---

Built as part of my hands-on machine learning journey, with a focus on understanding the complete process from raw data to a deployed AI application.
