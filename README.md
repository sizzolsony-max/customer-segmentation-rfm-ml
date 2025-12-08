# 📊 Customer Segmentation using RFM Analysis & K-Means Clustering

This project performs **customer segmentation** using **RFM (Recency, Frequency, Monetary) analysis** combined with **K-Means clustering**.  
It helps businesses group customers based on purchasing behavior to support **targeted marketing, personalized offers, and business growth strategies**.

---

## 🚀 Project Highlights

✔ Computes RFM scores for each customer from sales transaction data  
✔ Performs K-Means clustering to segment customers into meaningful groups  
✔ Visualizes clusters and RFM distribution  
✔ Outputs segmentation insights to support business decisions  

---

## 🧠 What is RFM?

| Metric | Meaning | Business Insight |
|--------|---------|------------------|
| **Recency (R)** | Days since last purchase | Lower = more active customer |
| **Frequency (F)** | Number of purchases | Higher = loyal customer |
| **Monetary (M)** | Total amount spent | Higher = high-value customer |

By combining R, F, and M, the model groups customers based on **behavioral similarity**.

---

## 📂 Project Structure

```text
customer-segmentation-rfm-ml/
├─ data/                        # Sales dataset (CSV)
├─ segmentation.py              # Main RFM + K-Means script
├─ requirements.txt             # Python dependencies
└─ README.md                    # Project documentation
```

---

## 🛠 Tech Stack

| Category | Technology |
|---------|------------|
| Language | Python |
| Data Processing | Pandas, NumPy |
| ML Algorithm | K-Means Clustering |
| Visualization | Matplotlib, Seaborn |
| Notebook / Script | Jupyter / Python script |

---

## ▶️ How to Run the Project

### 1️⃣ Install required libraries

```bash
pip install -r requirements.txt
```

### 2️⃣ Run the segmentation script

```bash
python segmentation.py
```

After execution, the script outputs:

- Cluster labels for each customer  
- Visualizations of segmentation results  
- Final CSV file with RFM scores + cluster numbers

---

## 📌 Sample Use Cases

🔹 Identify VIP customers  
🔹 Detect inactive customers for re-engagement campaigns  
🔹 Target discounts only to high-value clusters  
🔹 Prioritize loyal and frequent customers  

---

## 📈 Example Output Visuals

The project generates:
- **RFM heatmaps**
- **Customer distribution by cluster**
- **Scatter plot of Monetary vs Frequency vs Recency**

(Upload images here if available.)

---

## 🌐 Repository & Deployment (optional)

If deployed to GitHub or dashboard later, add links here:

```md
🔗 GitHub Repository: https://github.com/sizzolsony-max/customer-segmentation-rfm-ml
🔗 Dashboard / Web App (if deployed): https://customer-segmentation-rfm-ml-44ndlowgu9zehy2hxv2mgu.streamlit.app
```

---

## 💡 Future Improvements

🔹 Convert to Streamlit interactive dashboard  
🔹 Automate segmentation on Firebase / MySQL customer data  
🔹 Integrate marketing campaign recommendations  
🔹 Add time-series prediction for future spending

---

## 👨‍💻 Author

**Your Name — Data Analyst & Python Developer**  
📍 Passionate about Data Science, Machine Learning & Business Analytics

---

⭐ If you like this project, don’t forget to star the repository!
