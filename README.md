# 📈 Stock Market Analysis Dashboard

## 📌 Project Overview

This project analyzes **Nifty 50 stock market data** using Python and visualizes insights through an **interactive Streamlit dashboard**.

The project processes raw YAML stock data, converts it into structured datasets, performs financial analysis, and presents key market insights.

---

## 🚀 Features

### 📊 Data Processing

* Convert **YAML stock market data → CSV format**
* Clean and preprocess stock price datasets
* Handle missing values and formatting issues

### 📈 Financial Analysis

* Daily Return Calculation
* Top **Green Stocks (Best Performing)**
* Top **Red Stocks (Worst Performing)**
* Most **Volatile Stocks**
* **Sector-wise Performance Analysis**
* **Correlation Matrix** for stock relationships
* **Monthly Gain Analysis**

### 📉 Interactive Dashboard

Built using **Streamlit** to visualize:

* Market Summary
* Stock Price Trends
* Top Gainers & Losers
* Volatility Chart
* Sector Performance
* Correlation Heatmap

---

## 🛠️ Technologies Used

* **Python**
* **Pandas**
* **Matplotlib**
* **Seaborn**
* **Streamlit**
* **Git & GitHub**
* **Power BI**

---

## 📂 Project Structure

```
Stock_Analysis_Project
│
├── app
│   └── streamlit_app.py
│
├── scripts
│   ├── yaml_to_csv.py
│   ├── data_cleaning.py
│   ├── stock_analysis.py
│   └── sector_analysis.py
│
├── data
│   ├── csv_data
│   │   ├── stock_data.csv
│   │   └── clean_stock_data.csv
│   └── Sector_data.csv
│
├── requirements.txt
├── README.md
└── .gitignore
```

---

## ⚙️ Installation

Clone the repository:

```
git clone https://github.com/Arul7441/Stock_Analysis_Project.git
```

Move into the project folder:

```
cd Stock_Analysis_Project
```

Create virtual environment:

```
python3 -m venv venv
source venv/bin/activate
```

Install dependencies:

```
pip install -r requirements.txt
```

---

## ▶️ Running the Project

Run the Streamlit dashboard:

```
streamlit run app/streamlit_app.py
```

Open browser:

```
http://localhost:8501
```

---

## 📊 Example Insights

* TRENT showed the **highest cumulative return**
* BEL and M&M were among the **top performing stocks**
* INDUSINDBK and ASIANPAINT showed **negative returns**
* Retail and Defence sectors performed strongly

---

## 📹 Project Demo

A complete demonstration video explains:

* Data pipeline
* Python analysis
* Streamlit dashboard
* Power BI dashboard
* GitHub repository

---

## 👨‍💻 Author

**Arul**

GitHub:
https://github.com/Arul7441
