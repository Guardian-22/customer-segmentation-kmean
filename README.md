# 🛍️ Customer Segmentation using KMeans Clustering

## 📌 Project Overview

This project focuses on customer segmentation using the **KMeans clustering** algorithm.
By analyzing customer attributes such as Age, Annual Income, and Spending Score, the goal is to identify meaningful customer groups that can help businesses understand customer behavior and design targeted strategies.

**Key Objective:** Discover natural groupings in customer data to enable data-driven business decisions.

---

### Features Used
- **Age:** Customer age
- **Annual Income (k$):** Yearly income in thousands
- **Spending Score (1–100):** Customer spending behavior metric
- **Gender:** Customer gender (encoded)

---

## 🔍 Exploratory Data Analysis (EDA)

Key insights from EDA:

✓ Majority of customers aged **25–40 years**  
✓ Annual income distributed across all age groups with **no strict linear correlation**  
✓ Spending behavior varies significantly among similar-income customers  
✓ Scatter plots revealed **natural clustering patterns**  
✓ EDA validated the clustering approach

---

## ⚙️ Data Preprocessing

| Step | Action |
|------|--------|
| 1 | Removed non-informative columns (CustomerID) |
| 2 | Applied one-hot encoding to categorical features (Gender) |
| 3 | Normalized features using StandardScaler |
| 4 | Generated scaled feature matrix for clustering |

**Why preprocessing matters:** KMeans is distance-based and sensitive to feature scaling.

---

## 📊 Clustering Methodology

### Algorithm: KMeans Clustering

**Why KMeans?**
- ⚡ Computationally efficient
- 📈 Ideal for customer segmentation
- 🎯 Highly interpretable results
- 📉 Easy to visualize

### Finding Optimal Clusters

The **Elbow Method** was used:
1. Calculated inertia for k = 1 to n
2. Plotted inertia vs. number of clusters
3. Selected k at the "elbow point" (diminishing returns)

---

## ✅ Results & Insights

Based on the Elbow Method, the optimal number of clusters was determined to be k = 3.
Applying KMeans with three clusters resulted in clearly distinguishable customer segments.

Identified Customer Segments:

Cluster 0: Predominantly older customers with lower spending scores, indicating conservative purchasing behavior.

Cluster 1: Younger customers with high spending scores, representing frequent and high-value shoppers.

Cluster 2: Middle-aged customers with moderate spending behavior, showing balanced purchasing patterns.

| Outcome | Benefit |
|---------|---------|
| **Customer Segments Identified** | Meaningful cluster divisions |
| **Behavioral Patterns** | Insights into spending habits |
| **Actionable Intelligence** | Data-driven decision making |

### Business Applications
- 🎯 **Targeted Marketing:** Personalized campaigns per segment
- 💰 **Revenue Optimization:** Tailored pricing strategies
- 📍 **Customer Retention:** Segment-specific loyalty programs
- 🛒 **Product Recommendations:** Personalized offerings

---

## 🧠 Key Takeaways

This project demonstrates how **EDA + KMeans clustering** uncovers hidden patterns in customer data, enabling businesses to:
- Understand customer diversity
- Make data-driven decisions
- Improve customer satisfaction
- Maximize marketing ROI

---

## 🛠️ Technologies Used

| Category | Tools |
|----------|-------|
| **Language** | Python 3.x |
| **Data Processing** | Pandas, NumPy |
| **ML & Clustering** | Scikit-learn |
| **Visualization** | Matplotlib, Seaborn |

---

## 📁 Project Structure

```
Customer Segmentation/
│
├── data/
│   └── Mall_Customers.csv
├── eda.py                    # Exploratory data analysis
├── preprocess.py             # Data preprocessing pipeline
├── clustering.py             # KMeans clustering implementation
├── notebook.ipynb            # Interactive analysis notebook
├── requirements.txt          # Project dependencies
└── README.md                 # Project documentation
```

---

## 🚀 Quick Start

### Prerequisites
- Python 3.7+
- pip package manager

### Installation

1. **Clone the repository:**
   ```bash
   git clone <repository-url>
   cd "Customer Segmentation"
   ```

2. **Create and activate a virtual environment:**
```bash   
python -m venv venv
```
```bash
# Windows:
.\venv\Scripts\activate
# Mac/Linux:
source venv/bin/activate
```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

---

## 🤝 Contributing

Contributions are welcome! Feel free to fork, modify, and submit improvements.

---
