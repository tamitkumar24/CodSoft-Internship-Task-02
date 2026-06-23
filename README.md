#  Credit Card Fraud Detection 

[![Streamlit App](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://codsoft-internship-task-02-evx6cscwrx2xjb2hejvwza.streamlit.app/)

**Live Web App:** [Click here to test the Real-Time Fraud Guard](https://codsoft-internship-task-02-evx6cscwrx2xjb2hejvwza.streamlit.app/)

## Overview
This project is a high-precision Machine Learning web application engineered to detect anomalous, potentially fraudulent credit card swipes in real-time. In the financial sector, undetected credit card theft leads to massive institutional losses and severe customer dissatisfaction. This application acts as a proactive security barrier, evaluating behavioral transaction patterns instantly.

This project was developed as **Task 2** for the **CodSoft Machine Learning Internship**.

##  The Business Challenge & Engineering Solution
**The Problem:** Credit card fraud datasets suffer from extreme class imbalance. In this real-world dataset of over 1.2 million transactions, legitimate swipes accounted for **99.6%** of the data, while actual fraud accounted for just **0.4%**. Standard machine learning algorithms trained on raw data achieve 99% accuracy simply by predicting "Not Fraud" every time, rendering them completely useless for actual threat detection.

**The Solution:** 1. **Random Undersampling:** I extracted 100% of the verified fraud cases and matched them with an exact equal number of randomly sampled legitimate transactions, constructing a mathematically pure **50/50 balanced study arena**. 
2. **Behavioral Feature Engineering:** Instead of letting the model memorize specific names or card numbers (which causes fatal overfitting), I stripped personal identifiers and engineered two golden behavioral features: **Hour of the Swipe** and **Cardholder Age**.
3. **Standard Scaler Pipeline:** To prevent massive dollar amounts from statistically bullying smaller numerical features, the feature matrix was normalized. The web application features a pre-fit `StandardScaler` that intercepts live user input and scales it before passing it to the AI inference engine.

##  Model Performance & Gladiator Showdown
Three distinct classification models were pitted against each other on a strictly stratified test deck. Because general "Accuracy" is a misleading metric in fraud detection, models were evaluated on **Recall (Sensitivity)**—the exact percentage of actual thieves the model successfully caught.

| Algorithm | Overall Accuracy |  FRAUD CATCH RATE (Recall) | False Negative Risk |
| :--- | :---: | :---: | :---: |
| **Random Forest Classifier** | **98.47%** | **98.20%** | **Minimal (Top Performer)** |
| Decision Tree Classifier | 97.80% | 97.87% | Moderate |
| Logistic Regression | 81.35% | 75.42% | Critical (Fails to catch 1 in 4 thieves) |

The **Random Forest Classifier** completely dominated the showdown, successfully identifying **98.20% of all fraudulent transactions** while maintaining exceptionally high overall accuracy.

##  Tech Stack
* **Language:** Python
* **Data Manipulation & Processing:** `pandas`, `numpy`
* **Machine Learning & Preprocessing:** `scikit-learn` (StandardScaler, RandomForestClassifier)
* **Model Serialization:** `joblib`
* **Frontend & Web Deployment:** Streamlit Community Cloud

##  How to Run Locally

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/tamitkumar24/CodSoft-Internship-Task-02.git](https://github.com/tamitkumar24/CodSoft-Internship-Task-02.git)
   cd CodSoft-Internship-Task-02

   Install the required dependencies:
   
   pip install -r requirements.txt

   Launch the interface:

   streamlit run app.py

##  Repository Structure
app.py: The real-time Streamlit web application dashboard and translation engine.

fraud_rf_model.pkl: The serialized, pre-trained Random Forest champion model.

fraud_scaler.pkl: The fitted StandardScaler required to normalize live incoming web swipes.

fraud_columns.pkl: The exact feature blueprint ensuring user inputs match the model matrix.

requirements.txt: The explicit list of Python environment dependencies.

##Developed by Amit Kumar
