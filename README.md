# 💳 Fraud Detection using Machine Learning

![Python](https://img.shields.io/badge/Python-3.10-blue?logo=python)
![Streamlit](https://img.shields.io/badge/Streamlit-App-red?logo=streamlit)
![Scikit-Learn](https://img.shields.io/badge/Scikit--Learn-ML-orange?logo=scikitlearn)
![Render](https://img.shields.io/badge/Deployed%20on-Render-46E3B7?logo=render)

A Machine Learning web application that predicts whether a financial transaction is **Fraudulent** or **Legitimate** based on transaction details.

The project demonstrates an end-to-end Machine Learning workflow, including data preprocessing, model training, model serialization, deployment using **Streamlit**, and cloud hosting on **Render**.

---

# 🚀 Live Demo

👉 **Try the application here**

https://fraud-detection-1-avih.onrender.com

---

# 📷 Application Preview

### Home Page

<p align="center">
  <img src="image/pic.png" width="900">
</p>

> *(You can add more screenshots here, such as a prediction result page.)*

---

# 📌 Features

- Predicts whether a financial transaction is fraudulent or legitimate
- Interactive and user-friendly Streamlit interface
- Real-time predictions using a trained Machine Learning model
- Fast inference with a serialized model using Joblib
- Deployed on Render for online access
- Easy to set up and run locally

---

# 🛠️ Tech Stack

- Python
- Streamlit
- Scikit-learn
- Pandas
- NumPy
- Joblib

---

# 📂 Project Structure

```text
Fraud_Detection/
│
├── app.py
├── model.pkl
├── requirements.txt
├── README.md
├── image/
│   └── pic.png
└── ...
```

---

# 📁 Dataset

The model was trained using the **Fraud Detection Dataset** available on Kaggle.

**Dataset Link:**

https://www.kaggle.com/datasets/amanalisiddiqui/fraud-detection-dataset

---

# 🤖 Machine Learning Model

### Algorithm Used

- Logistic Regression

### Machine Learning Pipeline

- Data preprocessing
- Feature selection
- Model training
- Model serialization using Joblib
- Streamlit web application
- Deployment on Render

---

# 📊 Model Performance

| Metric | Score |
|---------|--------|
| Accuracy | **94.64%** |
| Recall (Fraud Class) | **0.93** |
| F1-Score (Fraud Class) | **0.04** |

### Classification Report

```text
              precision    recall    f1-score   support

Legitimate       1.00       0.95       0.97   1906322
Fraud            0.02       0.93       0.04      2464

Accuracy                              0.95   1908786
Macro Avg         0.51       0.94       0.51   1908786
Weighted Avg      1.00       0.95       0.97   1908786
```

> **Note:** The dataset is highly imbalanced, with legitimate transactions significantly outnumbering fraudulent ones. Therefore, metrics such as recall and F1-score provide additional insight into the model's ability to detect fraudulent transactions beyond overall accuracy.

---

# ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/soumya1301/Fraud_Detection.git
```

### 2. Move into the project directory

```bash
cd Fraud_Detection
```

### 3. Create a virtual environment

#### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

#### macOS/Linux

```bash
python3 -m venv venv
source venv/bin/activate
```

### 4. Install the required dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the application

```bash
streamlit run app.py
```

---

# 📈 How It Works

1. The user enters transaction details through the Streamlit interface.
2. The input data is preprocessed.
3. The trained Logistic Regression model analyzes the transaction.
4. The application predicts whether the transaction is **Fraudulent** or **Legitimate**.
5. The prediction is displayed instantly on the web interface.

---

# 💡 Future Improvements

- Improve fraud detection using ensemble models such as Random Forest and XGBoost
- Display prediction confidence/probability
- Add explainable AI using SHAP
- Support batch prediction through CSV upload
- Develop a REST API using FastAPI
- Dockerize the application for easier deployment

---

# 📦 Requirements

Main libraries used in this project:

- streamlit
- pandas
- numpy
- scikit-learn
- joblib

Install all dependencies using:

```bash
pip install -r requirements.txt
```

---
