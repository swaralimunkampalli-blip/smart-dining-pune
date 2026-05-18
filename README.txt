# 🍽️ Smart Dining Pune

> No more scrolling Zomato for 20 minutes.

A data-driven restaurant recommender built on real Zomato data from Pune. 
Find the best value-for-money restaurants based on your area, cuisine, and budget.

## 🔍 Problem It Solves
Customers struggle to choose restaurants that fit their budget and taste — 
and often overpay for mediocre food. This app uses data to surface hidden gems.

## ✦ Features
- Smart restaurant recommendations based on area, cuisine & budget
- Custom Value Score metric (rating ÷ cost) to find best value picks
- Interactive filters with dropdown autocomplete
- Best Value Pick card highlighting the top recommendation
- Cyberpunk UI built with Streamlit

## 📊 Key Insights from the Data
- Restaurants under ₹500 consistently match or beat expensive fine dining in ratings
- Kothrud, Viman Nagar and Baner are Pune's most restaurant-dense areas
- Street food joints dominate the value chart with ratings as high as 4.7

## 🛠️ Tech Stack
- Python, Pandas, Matplotlib, Seaborn, Streamlit
- Dataset: Zomato Pune Restaurants (Kaggle)

## 🚀 Run Locally
```bash
pip install streamlit pandas matplotlib seaborn
streamlit run app.py
```

## 📁 Dataset
[Pune Restaurants - Zomato on Kaggle](https://www.kaggle.com/datasets/nagar500/pune-restaurants-zomato)