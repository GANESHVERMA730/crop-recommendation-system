# 🌾 Crop Recommendation System

[![Streamlit App](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://crop-recommendation-system-130.streamlit.app/)

## 🚀 Live Demo
👉 [Click here to try the app!](https://crop-recommendation-system-130.streamlit.app/)

A data-driven web application that recommends the best crop to grow
based on soil nutrients and climate conditions — built as part of the
Innovative IT (Internal Test) project for Data Science subject.

---

## 👨‍💻 Team Members
## 👨‍💻 Team name: Shaktimaan ⭐

| Name | Roll Number |
|------|-------------|
| Ganesh Kumar Verma ⭐ | 202410101360130 |
| Raj Sharma | 202410101360129 |
| Abhash Mayank | 202410101360179 |
| Akash Gupta | 202410101360132 |

> ⭐ Project Lead

---

## 🏫 Institute Details

| Detail | Info |
|--------|------|
| **University** | Shri Ramswaroop Memorial University (SRMU) |
| **Course** | BCA (DS + AI) in Collaboration with IBM |
| **Year / Semester** | 2nd Year — 4th Semester |
| **Subject** | Data Science |
| **Faculty** | Rahul Sir |
| **Project Type** | Innovative IT — Internal Test |

---

## 📌 Project Overview

This project performs in-depth Exploratory Data Analysis (EDA) on an
agricultural dataset and builds a rule-based crop recommendation system.
The system recommends the most suitable crop based on soil nutrients
(N, P, K), temperature, humidity, pH, and rainfall using a
**Nearest Centroid approach** — achieving **91.77% accuracy** without
any Machine Learning model.

---

## 🛠️ Tech Stack

| Tool | Usage |
|------|-------|
| Python | Core programming language |
| Pandas & NumPy | Data cleaning & analysis |
| Matplotlib & Seaborn | Data visualization |
| Streamlit | Interactive web application |
| Jupyter Notebook | EDA & analysis notebook |

---

## 📊 Features

- ✅ Complete Exploratory Data Analysis (EDA)
- ✅ 10+ Data Visualizations (heatmap, boxplots, scatter plots, etc.)
- ✅ Nearest Centroid based Crop Recommendation
- ✅ 91.77% Recommendation Accuracy
- ✅ Interactive Web App using Streamlit
- ✅ Clean & beginner-friendly codebase

---

## 📁 Dataset

- **Source:** Kaggle — Crop Recommendation Dataset
- **Rows:** 2200
- **Crops:** 22 unique crops
- **Features:** 7 (N, P, K, temperature, humidity, ph, rainfall)
- **Missing Values:** None ✅

---

## 📷 Input Parameters

| Parameter | Description | Unit |
|-----------|-------------|------|
| N | Nitrogen content in soil | mg/kg |
| P | Phosphorus content in soil | mg/kg |
| K | Potassium content in soil | mg/kg |
| Temperature | Atmospheric temperature | °C |
| Humidity | Relative humidity | % |
| pH | Soil pH value | 0-14 |
| Rainfall | Annual rainfall | mm |

---

## 📂 Project Structure
crop-recommendation-system/
│
├── dataset/
│   └── Crop_recommendation.csv
│
├── notebook/
│   └── crop_analysis.ipynb
│
├── visuals/
│
├── app.py
├── requirements.txt
└── README.md

---

## ▶️ How to Run

**1. Clone the repository**
```bash
git clone https://github.com/GANESHVERMA730/crop-recommendation-system.git
cd crop-recommendation-system
```

**2. Install dependencies**
```bash
pip install -r requirements.txt
```

**3. Run the Streamlit app**
```bash
streamlit run app.py
```

---

## 🙏 Acknowledgements

- **Rahul Sir** — for guidance and project direction
- **IBM & SRMU** — for the BCA DS+AI curriculum
- **Kaggle** — for the open source dataset
