# 🏠 Smart House Price Prediction & Market Insights

![Python](https://img.shields.io/badge/Python-3.10-blue)
![Flask](https://img.shields.io/badge/Flask-Web%20App-black)
![Scikit-Learn](https://img.shields.io/badge/ML-Random%20Forest-green)
![PowerBI](https://img.shields.io/badge/Analytics-Power%20BI-yellow)
![Deployment](https://img.shields.io/badge/Deployed-Render-purple)

An end-to-end Machine Learning web application that predicts house prices and provides interactive housing market analytics.

---

## 🚀 Live Demo

🔗 **Live Application:**  
👉 https://house-price-prediction-gxo7.onrender.com/

---

## 📌 Project Overview

This project combines:

- 🧠 Machine Learning (Random Forest Regression)
- 🌐 Flask Web Application
- 📊 Power BI Analytics Dashboard
- 🎨 Clean & Modern UI
- ☁️ Cloud Deployment (Render)

Users can:

✔ Enter property details  
✔ Get instant predicted house price  
✔ View market trends & analytics  
✔ Explore interactive dashboard  

---

## 🧠 Machine Learning Details

**Algorithm Used:** Random Forest Regressor  
**Dataset:** Bangalore Housing Dataset  

### 🔧 Feature Engineering
- Extracted BHK from size column
- Cleaned `total_sqft` (range handling)
- Removed outliers
- Location-based grouping
- Created `price_per_sqft`

### 📈 Model Performance
- **R² Score ≈ 0.71**

The model handles:
- Non-linear pricing
- Location impact
- Large property variation

---

## 🌐 Web Application Features

### 🔮 Price Prediction
- Dynamic location dropdown
- One-hot encoding handling
- Modal popup result
- Lakhs → Crores auto conversion
- Input validation logic

### 📊 Analytics Dashboard
- KPI Cards:
  - Average Price
  - Highest Price
  - Total Listings
  - Avg Price per Sqft
- Visualizations:
  - Avg Price by Location
  - Price vs Sqft (Scatter + Trendline)
  - BHK vs Avg Price
  - Price Distribution
- Interactive slicers
- Power BI integration

---

## 🛠 Tech Stack

### Backend
- Python
- Flask
- Scikit-learn
- NumPy
- Gunicorn

### Frontend
- HTML5
- CSS3 (Custom Styling)
- Jinja2 Templates

### Data & Analytics
- Power BI Desktop
- DAX Calculations

### Deployment
- Render Cloud Platform
