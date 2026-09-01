# Customer Churn Prediction System

An end-to-end Machine Learning project that predicts whether a telecom customer is likely to churn. The project uses a **Random Forest Classifier**, **FastAPI**, and **Streamlit** to provide a complete machine learning prediction system.

## 📌 Project Overview

Customer churn occurs when a customer stops using a company's services. Predicting churn helps businesses identify customers who are at high risk of leaving and take proactive retention measures.

This project analyzes customer information such as:

* Customer tenure
* Contract type
* Internet service
* Monthly charges
* Total charges
* Payment method
* Online security
* Technical support
* Streaming services

The trained machine learning model predicts:

* **Churn Probability**
* **Prediction:** Churn / No Churn
* **Risk Level:** Low / Medium / High

---

## 🎯 Objective

The main objectives of this project are:

1. Understand the customer churn dataset.
2. Perform Exploratory Data Analysis (EDA).
3. Preprocess numerical and categorical features.
4. Train a machine learning model.
5. Evaluate the model using classification metrics and ROC-AUC.
6. Save the trained model and preprocessing pipeline.
7. Build a REST API using FastAPI.
8. Build an interactive dashboard using Streamlit.
9. Deploy the complete project structure through GitHub.

---

## 📊 Dataset

The project uses the **Telco Customer Churn** dataset.

Dataset size:

* **Rows:** 7,043
* **Original features:** 19
* **Target:** `Churn`

Target distribution:

| Churn    | Customers | Percentage |
| -------- | --------: | ---------: |
| No Churn |     5,174 |     73.46% |
| Churn    |     1,869 |     26.54% |

The dataset contains both numerical and categorical features.

### Numerical Features

* `SeniorCitizen`
* `tenure`
* `MonthlyCharges`
* `TotalCharges`

### Categorical Features

* `gender`
* `Partner`
* `Dependents`
* `PhoneService`
* `MultipleLines`
* `InternetService`
* `OnlineSecurity`
* `OnlineBackup`
* `DeviceProtection`
* `TechSupport`
* `StreamingTV`
* `StreamingMovies`
* `Contract`
* `PaperlessBilling`
* `PaymentMethod`

---

## 🔧 Technologies Used

### Programming

* Python

### Data Science

* Pandas
* NumPy
* Scikit-learn
* Matplotlib

### Backend

* FastAPI
* Uvicorn

### Dashboard

* Streamlit

### Development

* Jupyter Notebook
* VS Code
* Ubuntu/Linux
* Git
* GitHub

---

## 🧹 Data Preprocessing

The following preprocessing steps were performed:

1. Loaded the dataset using Pandas.
2. Inspected the dataset structure.
3. Checked missing values.
4. Separated features and target.
5. Identified numerical and categorical features.
6. Encoded categorical variables.
7. Split the dataset into training and testing sets.
8. Used a preprocessing pipeline for consistent transformation.

### Dataset Split

```text
Training samples: 5634
Testing samples: 1409
```

After encoding:

```text
Encoded features: 45
```

---

## 🤖 Machine Learning Model

The main model used in this project is:

**Random Forest Classifier**

Hyperparameter tuning was performed using cross-validation.

### Best Parameters

```text
n_estimators = 300
min_samples_split = 5
min_samples_leaf = 4
max_features = log2
max_depth = 10
```

### Best Cross-Validation ROC-AUC

```text
0.8477
```

---

## 📈 Model Performance

The final model achieved approximately:

```text
Accuracy: 75.59%
ROC-AUC: 84.13%
```

### Classification Report

| Class    | Precision | Recall | F1-Score |
| -------- | --------: | -----: | -------: |
| No Churn |      0.91 |   0.75 |     0.82 |
| Churn    |      0.53 |   0.78 |     0.63 |

The model gives particular importance to **recall for the Churn class**, because identifying customers who may leave is important for retention strategies.

---

## 🔍 Important Features

Some of the important features identified by the model include:

```text
Contract_Month-to-month
tenure
TotalCharges
Contract_Two year
OnlineSecurity_No
TechSupport_No
InternetService_Fiber optic
MonthlyCharges
PaymentMethod_Electronic check
Contract_One year
```

These features provide useful insights into factors associated with customer churn.

---

# 🚀 FastAPI

A REST API was developed using FastAPI.

The main prediction endpoint is:

```text
POST /predict
```

The API accepts customer information and returns:

```json
{
    "churn_probability": 0.8993,
    "prediction": "Churn",
    "risk_level": "High"
}
```

### Run FastAPI

From the project directory:

```bash
cd api
uvicorn main:app --reload
```

The API will be available at:

```text
http://127.0.0.1:8000
```

FastAPI documentation:

```text
http://127.0.0.1:8000/docs
```

---

# 🖥️ Streamlit Dashboard

An interactive Streamlit dashboard was created on top of the FastAPI service.

The dashboard allows users to:

* Enter customer information.
* Send customer information to the API.
* Receive churn predictions.
* View churn probability.
* View No-Churn probability.
* View risk level.
* Receive recommended business actions.
* View prediction history.
* Clear prediction history.

### Run Streamlit

Open another terminal:

```bash
cd dashboard
streamlit run app.py
```

The dashboard will be available at:

```text
http://localhost:8501
```

---

# 📁 Project Structure

```text
customer_churn_project/
│
├── api/
│   └── main.py
│
├── dashboard/
│   └── app.py
│
├── data/
│   └── Telco-Customer-Churn.csv
│
├── models/
│   ├── preprocessor.pkl
│   └── random_forest_churn_model.pkl
│
├── notebooks/
│   ├── 01_data_understanding.ipynb
│   ├── 02_feature_engineering.ipynb
│   └── 03_model_training.ipynb
│
├── .gitignore
├── README.md
└── requirements.txt
```

---

# ▶️ How to Run the Project

### 1. Clone the repository

```bash
git clone https://github.com/yashwanth6708/customer-churn-prediction.git
```

### 2. Enter the project

```bash
cd customer-churn-prediction
```

### 3. Create a virtual environment

```bash
python3 -m venv venv
```

### 4. Activate the environment

Linux/Ubuntu:

```bash
source venv/bin/activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Start FastAPI

```bash
cd api
uvicorn main:app --reload
```

### 7. Start Streamlit

Open another terminal:

```bash
cd dashboard
streamlit run app.py
```

---

# 🔮 Example Prediction

Example high-risk customer:

```json
{
    "churn_probability": 0.8993,
    "prediction": "Churn",
    "risk_level": "High"
}
```

Example low-risk customer:

```json
{
    "churn_probability": 0.0567,
    "prediction": "No Churn",
    "risk_level": "Low"
}
```

---

# 💡 Business Use Case

A telecom company can use this system to identify customers who are likely to churn.

For example:

```text
High Risk Customer
        ↓
Identify customer
        ↓
Analyze customer characteristics
        ↓
Offer retention strategy
        ↓
Discount / support / better plan
        ↓
Reduce customer churn
```

---

# 🔮 Future Improvements

Possible improvements include:

* Add a permanent prediction database.
* Add user authentication.
* Add customer ID tracking.
* Add interactive charts.
* Add model comparison.
* Add automated model retraining.
* Deploy FastAPI and Streamlit to the cloud.
* Add monitoring for model performance.
* Add customer retention recommendations.
* Add Docker support.

---

# 👨‍💻 Author

**Yashwanth Kumar**

GitHub:

```text
https://github.com/yashwanth6708
```

---

## ⭐ Project Highlights

```text
Machine Learning
      +
Feature Engineering
      +
Random Forest
      +
FastAPI
      +
Streamlit
      +
Git/GitHub
      =
End-to-End ML Application
```
