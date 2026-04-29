# 🛒 Amazon PurchaseIQ — Customer Purchase Pattern Analyser

A **dark-themed, advanced analytics dashboard** built specifically around your **Amazon product dataset**.

## 🚀 Quick Start

```bash
# 1. Install Python dependencies (Python 3.9+ required)
pip install -r requirements.txt

# 2. Run the dashboard
python app.py

# 3. Open your browser
http://127.0.0.1:8050
```

---

## 📊 Dashboard Pages (8 Total)

| Page | What You'll Analyse |
|------|---------------------|
| 🏠 **Overview** | 6 KPIs, category donut, avg discount bar, rating histogram, price tiers, top 10 popular products, sub-category counts |
| 📦 **Product Analysis** | Top 15 by revenue proxy, savings vs price scatter, price vs rating LOWESS trend, top 10 by ₹ savings |
| 🏷️ **Category Insights** | Treemap (category→sub→revenue), heatmap (category×discount), sub-cat rating bar, sunburst (category→price tier) |
| 💸 **Discount & Price** | Discount bucket bar, discount vs rating scatter (OLS), actual vs discounted price overlay, box plots |
| ⭐ **Rating Analytics** | Rating bucket donut, reviews vs rating scatter, value score analysis, top rated products, heatmap |
| 🔍 **Deep Search** | Live product search with instant charts + detailed product cards |
| 🤖 **ML Clusters** | K-Means (5 clusters) on price/discount/rating/reviews, PCA 2D scatter, radar profile chart |
| 📊 **Summary Table** | Sortable, filterable full product table with all metrics |

---

## 🎛️ Global Filters (Filter Bar at Top)

Slice all pages simultaneously by:
- 🏷️ **Category** (Electronics, Computers & Accessories, Home & Kitchen…)
- 📂 **Sub-Category**
- 💰 **Price Tier** (Budget / Mid / Premium / High-End / Luxury)
- 💸 **Discount Bucket** (0–10%, 11–25%, 26–50%, 51–75%, 76–100%)
- ⭐ **Rating Bucket** (< 3.0 → 4.5–5.0)

---

## 📁 Project Structure

```
amazon_dashboard/
│
├── app.py              ← Main Dash application (run this!)
├── loader.py           ← Data cleaning & feature engineering
├── requirements.txt    ← Python dependencies
├── README.md           ← This file
│
└── data/
    └── amazon.csv      ← Your uploaded Amazon dataset
```

---

## 🧠 Features & Techniques

- **Revenue Proxy** = discounted_price × log(1 + rating_count)
- **Value Score** = (rating/5) × (1 + discount%/100)
- **Popularity Score** = log(1 + rating_count) × rating
- **K-Means Clustering** — 5 clusters on 7 features, visualised via PCA
- **LOWESS & OLS trendlines** — price vs rating, discount vs rating
- **Hierarchical treemaps & sunbursts** — category drill-down
- **Live search** — instant product search with charts

---

## 💡 Tech Stack

| Library | Purpose |
|---------|---------|
| **Dash 2.x** | Web framework |
| **Plotly** | Interactive charts |
| **Dash Bootstrap Components** | Layout |
| **Pandas / NumPy** | Data wrangling |
| **Scikit-learn** | K-Means, PCA, StandardScaler |
