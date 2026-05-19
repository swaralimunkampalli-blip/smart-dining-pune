# 🍽️ Zomato Value For Money Restaurant Finder — Pune

> Stop scrolling Zomato for 20 minutes. Let the data decide.

A data-driven web app that analyzes **5,400+ real Zomato restaurants across Pune** and recommends the best value-for-money dining options based on your area, cuisine preference and budget — powered by a custom-built **Value Score metric**.

---

## 🔍 The Problem

Customers on Zomato spend too much time scrolling through hundreds of options, often ending up overpaying for mediocre food. There's no easy way to find restaurants that are *both* highly rated *and* affordable.

## 💡 The Solution

A smart recommender that filters restaurants by your preferences and ranks them using a **Value Score** — a custom metric I designed that rewards high ratings at low cost.

```
Value Score = Rating ÷ (Cost for 2 ÷ 100)
```

Higher score = better food for less money.

---

## ✦ Features

- 📍 Filter by **area** across 80+ Pune localities
- 🍴 Filter by **cuisine** across 50+ food categories
- 💰 Set your **max budget** for two people
- ⭐ Set a **minimum rating** threshold
- 🏆 **Best Value Pick** — spotlight card for the top recommendation
- 🗺️ **Navigate button** — opens Google Maps directions instantly
- 📊 Data-backed insights, not sponsored results

---

## 📊 Key Insights from the Analysis

- Restaurants under ₹500 **consistently match or beat** fine dining places costing 10x more in ratings
- **Kothrud, Viman Nagar and Baner** are Pune's most restaurant-dense areas
- Street food joints dominate the value chart with ratings as high as **4.7**
- Spending more does **not** guarantee better food in Pune

---

## 🛠️ Tech Stack

| Tool | Purpose |
|---|---|
| Python | Core language |
| Pandas | Data cleaning & analysis |
| Streamlit | Web app framework |
| Matplotlib & Seaborn | EDA visualizations |
| urllib.parse | Google Maps URL encoding |

---

## 📁 Project Structure

```
zomato-value-finder/
│
├── app.py                     ← Main Streamlit app
├── zomato_outlet_final.csv    ← Dataset (Zomato Pune)
├── notebooks/
│   └── 01_eda.ipynb           ← Exploratory Data Analysis
└── README.md
```

---

## 🚀 Run Locally

**1. Clone the repository**
```bash
git clone https://github.com/swaralimunkampalli-blip/zomato-value-finder.git
cd zomato-value-finder
```

**2. Install dependencies**
```bash
pip install streamlit pandas matplotlib seaborn
```

**3. Run the app**
```bash
streamlit run app.py
```

App opens at `http://localhost:8501`

---

## 📦 Dataset

**Source:** [Pune Restaurants — Zomato on Kaggle](https://www.kaggle.com/datasets/nagar500/pune-restaurants-zomato)

| Detail | Info |
|---|---|
| Rows | 5,433 restaurants |
| Columns | 11 (name, location, cuisine, rating, cost, reviews etc.) |
| City | Pune, Maharashtra |
| Source | Zomato (scraped via Kaggle) |

---

## 🧹 Data Cleaning Steps

- Removed `\r\n` and `...` artifacts from restaurant names
- Stripped `Rs.` prefix and commas from cost column → converted to numeric
- Extracted review counts from strings like `"(707 Reviews)"` using regex
- Dropped rows missing `dine_rating` or `cost` (604 rows removed)
- Created custom `value_score` column

---

## 🎯 How the Recommender Works

```python
# Step 1 — Filter by location
filtered = df[df['loc'].str.contains(location, case=False)]

# Step 2 — Filter by cuisine
filtered = filtered[filtered['cuisine'].str.contains(cuisine, case=False)]

# Step 3 — Filter by budget
filtered = filtered[filtered['cost'] <= max_budget]

# Step 4 — Filter by minimum rating
filtered = filtered[filtered['dine_rating'] >= min_rating]

# Step 5 — Sort by Value Score (best first)
filtered = filtered.sort_values('value_score', ascending=False)

# Step 6 — Return top 5
result = filtered.head(5)
```

---

## 📸 Screenshots

> Add screenshots of your app here after deployment!

---

## 🌐 Live Demo

> Coming soon — deploying on Streamlit Cloud

---

## 👩‍💻 Built By

**Swarali** — [@swaralimunkampalli-blip](https://github.com/swaralimunkampalli-blip)

Data Science student passionate about turning raw data into real solutions.

---

*Data source: Zomato Pune via Kaggle · Built with Streamlit · Not affiliated with Zomato*
