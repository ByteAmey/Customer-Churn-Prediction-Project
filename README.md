<div align="center">

# 🏦 Bank Customer Churn Prediction

**Can we tell which customers are about to leave a bank, before they actually leave?**

![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![XGBoost](https://img.shields.io/badge/Model-XGBoost-orange)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?logo=fastapi&logoColor=white)
![MySQL](https://img.shields.io/badge/MySQL-4479A1?logo=mysql&logoColor=white)

</div>

<!-- Add a screenshot of your app: save it as screenshot.png and remove these comment marks
![App screenshot](screenshot.png)
-->

## 👋 What is this project?

When a customer closes their account and leaves, it is called **churn**. A bank would like to know who might leave early enough to do something about it, like calling them or giving a better offer.

In this project I took data of 10,000 bank customers, studied who left and who stayed, and trained a model to spot the pattern. Then I built a small website around it. You type in a customer's details, click **Predict**, and it tells you **Exited** or **Not Exited**.

## 🔄 How it works

```mermaid
flowchart LR
    A[Customer data] --> B[Cleaning and analysis]
    B --> C[Model training]
    C --> D[Saved model]
    D --> E[FastAPI server]
    F[(MySQL: new customers)] --> E
    G[Web page] <--> E
```

## 📊 The data

The file is `Churn_Modelling.csv`. Each row is one customer.

| Column | What it means |
|---|---|
| `CreditScore` | The customer's credit score |
| `Geography` | France, Spain or Germany |
| `Gender` | Male or Female |
| `Age` | Age in years |
| `Tenure` | Years with the bank |
| `Balance` | Money in the account |
| `NumOfProducts` | How many bank products they use |
| `HasCrCard` | Has a credit card (1 = yes, 0 = no) |
| `IsActiveMember` | Is an active member (1 = yes, 0 = no) |
| `EstimatedSalary` | Estimated yearly salary |
| `Exited` | **What we predict** (1 = left, 0 = stayed) |

The file also has `RowNumber`, `CustomerId` and `Surname`. I removed them before training, because an ID or a name should not decide whether someone leaves.

## 🔍 What I found in the data

About **2 out of every 10 customers left**. Some groups left much more than others:

- **Germany:** 32% left, about double France (16%) and Spain (17%).
- **Women:** 25% left, compared with 16% of men.
- **Inactive members:** 27% left, compared with 14% of active members.
- **Products:** customers with 2 products were the most loyal (only 8% left). With 1 product it was 28%. With 3 or 4 it was very high, but those groups are small.

These are patterns in this data. They don't prove *why* people left.

## 🧠 How I built the model

**1. Turned words into numbers.** A model can't read "France" or "Female", so I used label encoding to give each one a number.

**2. Kept some data aside.** I trained on 8,000 customers and kept 2,000 hidden for testing. It's like keeping the exam paper away from a student while they study.

**3. Fixed the imbalance.** Far more people stayed than left, so a lazy model could just say "stayed" every time and be right about 80% of the time. I used **SMOTE**, which creates extra example customers similar to the ones who left, so the model learns both sides. These examples were added only to training data, never to the test data.

**4. Compared three models.** I tested each one 5 times on different slices of the training data (cross-validation).

| Model | F1 score |
|---|---|
| Decision Tree | 0.50 |
| Random Forest | 0.57 |
| **XGBoost** ✅ | **0.58** |

F1 is a single score that balances catching leavers against raising false alarms. Higher is better, and 1.0 is perfect. XGBoost came out slightly ahead, so I used it.

## 🎯 How good is it?

On the 2,000 customers the model had never seen:

- **Accuracy: 80%.** It was right for 8 out of 10 customers.
- **Recall: 68%.** Of 407 customers who really left, it caught 277.
- **Precision: 51%.** When it says "this one will leave", it is right about half the time.

|  | Model said stayed | Model said exited |
|---|---|---|
| **Really stayed** | 1327 ✅ | 266 ❌ |
| **Really exited** | 130 ❌ | 277 ✅ |

So it is **not perfect**. It works better as a warning list of customers to check on than as a final answer.

## 📁 Folder structure

```
Customer-Churn-Prediction-Project/
├── app/                  # website and server
│   ├── server.py
│   ├── index.html
│   ├── scripts.js
│   └── style.css
├── training/             # notebook, data and saved model
│   ├── data/Churn_Modelling.csv
│   ├── saved_models/
│   │   ├── customer_churn_model.pkl
│   │   └── encoder.pkl
│   └── model.ipynb
├── sql/churn_analysis.sql
├── requirements.txt
└── README.md
```

## 🚀 Run it on your computer

You need **Python** and **MySQL** installed.

### Step 1: Download the project

```bash
git clone https://github.com/<your-username>/Customer-Churn-Prediction-Project.git
cd Customer-Churn-Prediction-Project
```

### Step 2: Install the libraries

```bash
python -m venv venv
venv\Scripts\activate        # Windows
# source venv/bin/activate   # macOS / Linux
pip install -r requirements.txt
```

### Step 3: Set up the database

1. In MySQL, run `CREATE DATABASE Churn_db;`
2. Import the CSV into a table called `Churn_stg` (the Table Data Import Wizard in MySQL Workbench works).
3. Run `sql/churn_analysis.sql`. It checks the data and creates two views. `JoinData_vw` holds new customers, meaning those whose `Exited` value is empty.

The CSV has no new customers, so add a test one:

```sql
INSERT INTO Churn_stg
  (RowNumber, CustomerId, Surname, CreditScore, Geography, Gender, Age,
   Tenure, Balance, NumOfProducts, HasCrCard, IsActiveMember, EstimatedSalary, Exited)
VALUES
  (10001, 99999999, 'Sample', 650, 'Germany', 'Female', 45,
   3, 60000, 1, 1, 0, 50000, NULL);
```

### Step 4: Start the app

The app connects to MySQL on your computer as `root`, so give it your password:

```bash
$env:DB_PASSWORD="your_password"      # Windows PowerShell
# export DB_PASSWORD="your_password"  # macOS / Linux

cd app
uvicorn server:app --reload
```

Now open **http://127.0.0.1:8000** 🎉

## 🖱️ Using the app

- **Check one customer:** fill in the form and click **Predict**.
- **New customers from database:** click **Show predictions** to see a result for every new customer.

Developers can also call `POST /predict` and `GET /predict_new` directly. FastAPI lists them at `http://127.0.0.1:8000/docs`.

## 🔁 Training the model again

Run `pip install notebook`, then open `training/model.ipynb`. It saves two `.pkl` files in `training/`. Move them into `training/saved_models/`.

## 🌱 What I want to improve next

- Catch more leavers with fewer false alarms
- Show the chance of leaving (like 72%), not only yes or no
- Show which details pushed the prediction

---

<div align="center">

Made by **Amey**. If you found this useful, a ⭐ on the repo would be great.

</div>
