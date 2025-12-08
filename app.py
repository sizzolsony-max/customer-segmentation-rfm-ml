import streamlit as st
import pandas as pd
from datetime import datetime
from sklearn.cluster import KMeans

st.title("📊 Customer Segmentation using RFM & K-Means")

st.write(
    "This app performs **RFM (Recency, Frequency, Monetary)** based customer segmentation "
    "using a small sample dataset and K-Means clustering."
)

# ---------- 1) SAMPLE TRANSACTION DATA ----------
data = {
    "customer_id": [1, 1, 2, 2, 2, 3, 3, 4, 5, 5, 6, 7],
    "order_date": [
        "2024-05-01", "2024-06-15",
        "2024-01-10", "2024-02-14", "2024-06-01",
        "2024-03-20", "2024-06-10",
        "2024-01-05",
        "2024-04-09", "2024-06-18",
        "2024-02-25",
        "2024-06-05",
    ],
    "amount": [500, 700, 200, 300, 400, 150, 600, 100, 800, 900, 250, 1000],
}

df = pd.DataFrame(data)
df["order_date"] = pd.to_datetime(df["order_date"])

st.subheader("🧾 Sample Transactions")
st.dataframe(df)

# ---------- 2) RFM CALCULATION ----------
st.subheader("📐 RFM Calculation")

# Assume "today" for recency calculation
today_date = datetime(2024, 7, 1)

rfm = df.groupby("customer_id").agg({
    "order_date": lambda x: (today_date - x.max()).days,  # Recency
    "customer_id": "count",                               # Frequency
    "amount": "sum"                                       # Monetary
})

rfm.columns = ["Recency", "Frequency", "Monetary"]

st.write("RFM Table:")
st.dataframe(rfm)

# ---------- 3) K-MEANS CLUSTERING ----------
st.subheader("🧮 K-Means Clustering on RFM")

# Slider to choose number of clusters
k = st.slider("Select number of clusters (K):", min_value=2, max_value=5, value=3)

# Run KMeans
model = KMeans(n_clusters=k, random_state=42, n_init=10)
rfm_for_model = rfm[["Recency", "Frequency", "Monetary"]]
rfm["Cluster"] = model.fit_predict(rfm_for_model)

st.write("RFM with Cluster Labels:")
st.dataframe(rfm)

# ---------- 4) CLUSTER SUMMARY ----------
st.subheader("📊 Cluster Summary (Average R, F, M)")

cluster_summary = rfm.groupby("Cluster").mean().round(1)
st.dataframe(cluster_summary)

st.caption("Sample RFM segmentation app for portfolio / learning purposes.")
