<div align="center">

# 🏦 Bank Customer Churn Prediction

### Spot the customers who may leave, *before* they do.

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![XGBoost](https://img.shields.io/badge/XGBoost-EB6C2D?style=for-the-badge)
![scikit-learn](https://img.shields.io/badge/scikit--learn-F7931E?style=for-the-badge&logo=scikitlearn&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white)
![MySQL](https://img.shields.io/badge/MySQL-4479A1?style=for-the-badge&logo=mysql&logoColor=white)
![JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E?style=for-the-badge&logo=javascript&logoColor=black)

| 👥 Customers studied | 🎯 Test accuracy | 🔎 Leavers caught | ⚖️ F1 (leavers) |
|:---:|:---:|:---:|:---:|
| **10,000** | **80%** | **68%** | **0.58** |

[Features](#-features) • [Insights](#-what-the-data-says) • [Model](#-the-model) • [Quick start](#-quick-start) • [API](#-api)

</div>

<!-- Add a screenshot of your app: save it as screenshot.png and remove these comment marks
![App screenshot](screenshot.png)
-->

---

## 💡 Why this project?

When a customer closes their account, it is called **churn**. If a bank can see it coming, it has a chance to act: make a call, fix a problem or offer a better deal.

This project goes the whole way, from raw data to a working web app: **SQL checks → exploration → model training → API → website**.

## ✨ Features

- 🧍 **Check one customer:** fill in a form and get **Exited** or **Not Exited**, with the churn probability.
- 🗄️ **Score new customers in bulk:** one click predicts everyone in the database whose outcome is still unknown.
- 🎨 **Clear results:** a dark interface with red for likely leavers and green for likely stayers.
- ⚡ **REST API:** built with FastAPI, with automatic interactive docs.

## 🔄 How it works

```mermaid
flowchart LR
    subgraph Training
        A[📄 CSV data] --> B[🔍 Exploration] --> C[⚖️ SMOTE + XGBoost] --> D[💾 Saved model]
    end
    subgraph App
        G[🖥️ Web page] <--> E[⚡ FastAPI]
        F[(🗄️ MySQL)] --> E
    end
    D --> E
```

## 📊 What the data says

About **1 in 5 customers (20.4%) left**.

**Age stands out.** Churn rate by age group:

```text
18–30  ██                        7.5%
31–40  ████                     12.1%
41–50  ███████████              34.0%
51–60  ███████████████████      56.2%
61+    ████████                 24.8%
```

| Group | Churn rate | Compared with |
|---|:---:|---|
| 🇩🇪 Germany | **32.4%** | France 16.2%, Spain 16.7% |
| 👩 Women | **25.1%** | Men 16.5% |
| 💤 Inactive members | **26.9%** | Active members 14.3% |
| 📦 1 product | **27.7%** | 2 products: only 7.6% |
| ⚠️ 3 or 4 products | **83% and 100%** | Small groups: 266 and 60 customers |

> These are patterns in this dataset. They don't prove *why* people left.

## 🧠 The model

1. **Clean up:** removed `RowNumber`, `CustomerId` and `Surname`, since an ID or a name should not drive a prediction.
2. **Encode:** label encoding for `Geography` and `Gender`.
3. **Split:** 8,000 customers for training and 2,000 held back for testing (stratified).
4. **Balance:** **SMOTE** creates extra examples of leavers, using training data only.
5. **Compare:** 5-fold cross-validation, with SMOTE applied inside each fold.

| Model | Cross-validation F1 |
|---|:---:|
| Decision Tree | 0.50 |
| Random Forest | 0.57 |
| 🏆 **XGBoost** | **0.58** |

Final settings: `n_estimators=300`, `max_depth=4`, `learning_rate=0.03`.

### 🎯 Results on unseen customers

|  | Predicted: stayed | Predicted: exited |
|---|:---:|:---:|
| **Actually stayed** | ✅ 1327 | ❌ 266 |
| **Actually exited** | ❌ 130 | ✅ 277 |

- **Recall 68%:** it caught 277 of the 407 customers who left.
- **Precision 51%:** when it flags someone, it is right about half the time.

**Honest take:** use it as a shortlist of customers to check on, not as a final verdict.

## 🗂️ The data

`Churn_Modelling.csv` has one row per customer.

| Column | Meaning |
|---|---|
| `CreditScore` | Credit score |
| `Geography` | France, Spain or Germany |
| `Gender` | Male or Female |
| `Age` | Age in years |
| `Tenure` | Years with the bank |
| `Balance` | Account balance |
| `NumOfProducts` | Number of bank products used |
| `HasCrCard` | Has a credit card (1 = yes) |
| `IsActiveMember` | Is an active member (1 = yes) |
| `EstimatedSalary` | Estimated yearly salary |
| `Exited` | 🎯 **Target:** 1 = left, 0 = stayed |

## 📁 Project structure

```text
Customer-Churn-Prediction-Project/
├── app/
│   ├── server.py
│   ├── index.html
│   ├── scripts.js
│   └── style.css
├── training/
│   ├── data/Churn_Modelling.csv
│   ├── saved_models/
│   │   ├── customer_churn_model.pkl
│   │   └── encoder.pkl
│   ├── explore.py
│   ├── train.py
│   └── model.ipynb
├── sql/churn_analysis.sql
├── requirements.txt
└── README.md
```

## 🚀 Quick start

You need **Python** and **MySQL**.

### 1. Clone and install

```bash
git clone https://github.com/<your-username>/Customer-Churn-Prediction-Project.git
cd Customer-Churn-Prediction-Project
python -m venv venv
venv\Scripts\activate        # Windows
# source venv/bin/activate   # macOS / Linux
pip install -r requirements.txt
```

### 2. Set up the database

1. In MySQL, run `CREATE DATABASE Churn_db;`
2. Import the CSV into a table named `Churn_stg` (MySQL Workbench's Table Data Import Wizard works).
3. Run `sql/churn_analysis.sql`. It checks the data and creates two views. `JoinData_vw` holds new customers, whose `Exited` value is empty.

The CSV has no new customers, so add a test one:

```sql
INSERT INTO Churn_stg
  (RowNumber, CustomerId, Surname, CreditScore, Geography, Gender, Age,
   Tenure, Balance, NumOfProducts, HasCrCard, IsActiveMember, EstimatedSalary, Exited)
VALUES
  (10001, 99999999, 'Sample', 650, 'Germany', 'Female', 45,
   3, 60000, 1, 1, 0, 50000, NULL);
```

### 3. Start the app

The app connects to local MySQL as `root`, so set your password first:

```bash
$env:DB_PASSWORD="your_password"      # Windows PowerShell
# export DB_PASSWORD="your_password"  # macOS / Linux

cd app
uvicorn server:app --reload
```

Open **http://127.0.0.1:8000** 🎉

## 🔌 API

| Method | Endpoint | What it does |
|---|---|---|
| `POST` | `/predict` | Predicts one customer |
| `GET` | `/predict_new` | Predicts all new customers in MySQL |

<details>
<summary><b>Example request</b></summary>

```json
{
  "CreditScore": 650, "Geography": "Germany", "Gender": "Female",
  "Age": 45, "Tenure": 3, "Balance": 60000, "NumOfProducts": 1,
  "HasCrCard": 1, "IsActiveMember": 0, "EstimatedSalary": 50000
}
```

The response has two fields: `prediction` and `probability`.

</details>

Interactive docs: `http://127.0.0.1:8000/docs`

## 🔁 Explore and retrain

```bash
cd training
python explore.py   # charts and data summary
python train.py     # compare models, train and save
```

Training writes `customer_churn_model.pkl` and `encoder.pkl` into `training/`. Move both into `training/saved_models/`.

## 🌱 Roadmap

- [ ] Catch more leavers with fewer false alarms
- [ ] Tune the decision threshold and model settings
- [ ] Show which details pushed each prediction
- [ ] Deploy the app online

---

<div align="center">

Made by **Amey**. If you found this useful, a ⭐ on the repo would be great.

</div>
