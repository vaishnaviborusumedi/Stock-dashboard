# 📈 Stock Analyzer Dashboard

A full-stack **stock analysis and visualization dashboard** built using **Python (FastAPI), Pandas, HTML, CSS, JavaScript, and Chart.js**.
The application fetches real-time stock data, processes it, and presents it in an interactive and visually intuitive format.

---

## 🚀 Project Overview

The Stock Analyzer Dashboard allows users to:

* Search for any stock symbol (e.g., AAPL, GOOGL)
* View historical stock price trends
* Analyze key financial metrics
* Understand stock behavior through visual insights

This project simulates a **mini financial analytics system**, similar to tools used in fintech platforms.

---

## 🧠 Key Features

* 📊 **Interactive Stock Charts**

  * Line chart showing price trends over time

* 💡 **Real-Time Financial Insights**

  * Current Price
  * Price Change & Percentage Change
  * Highest Price (selected period)
  * Lowest Price
  * Volume

* ⚡ **Fast Backend API**

  * Built using FastAPI for efficient data handling

* 🎨 **Modern UI Dashboard**

  * Styled using HTML, CSS
  * Dynamic updates using JavaScript

---

## 🏗️ Architecture

```
Frontend (HTML, CSS, JS)
        ↓
FastAPI Backend (Python)
        ↓
yFinance API (Stock Data)
        ↓
Pandas (Data Processing)
        ↓
JSON Response
        ↓
Chart.js (Visualization)
```

---

## 🛠️ Tech Stack

### Backend

* Python
* FastAPI
* Pandas
* yFinance

### Frontend

* HTML
* CSS
* JavaScript
* Chart.js

### Deployment

* Render (Cloud Hosting)
* GitHub (Version Control)

---

## 📂 Project Structure

```
stock-dashboard/
│
├── static/
│   ├── style.css
│   └── script.js
│
├── templates/
│   └── index.html
│
├── main.py
├── requirements.txt
└── README.md
```

---

## ⚙️ Installation & Setup

### 1. Clone Repository

```
git clone https://github.com/your-username/stock-dashboard.git
cd stock-dashboard
```

### 2. Install Dependencies

```
pip install -r requirements.txt
```

### 3. Run Application

```
uvicorn main:app --reload
```

### 4. Open in Browser

```
http://127.0.0.1:8000
```

---

## 🌐 Deployment (Render)

1. Push code to GitHub
2. Go to Render
3. Create new **Web Service**
4. Connect repository
5. Use:

**Build Command:**

```
pip install -r requirements.txt
```

**Start Command:**

```
uvicorn main:app --host 0.0.0.0 --port 10000
```

---

## 📊 Example Insights

The dashboard provides:

* 📈 Trend direction (upward/downward)
* 📉 Daily price fluctuations
* 🔍 Category-based financial understanding
* 💰 Quick decision-making indicators

---

## 🔮 Future Enhancements

* Moving Average (MA) indicators
* RSI (Relative Strength Index)
* Multi-stock comparison
* User authentication
* Portfolio tracking
* Database integration (PostgreSQL)

---

## 🎯 Learning Outcomes

This project demonstrates:

* Full-stack development (Frontend + Backend)
* API integration
* Data analysis using Pandas
* Data visualization
* Cloud deployment
* System design thinking

---

## 📌 Conclusion

This project transforms raw stock data into meaningful insights through structured architecture and visualization. It reflects real-world financial systems at a smaller scale and highlights strong skills in **Python development, data processing, and web engineering**.

---

## 👩‍💻 Author

Vaishnavi Reddy
AI/ML Graduate | Python Developer | Data Enthusiast

---
