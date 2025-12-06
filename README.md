# Customer Segmentation using RFM & K-Means

This project segments customers for an e-commerce business using RFM (Recency, Frequency, Monetary) features and K-Means clustering to identify VIP, Loyal, At-Risk, and Occasional customer groups.

## Objective
Help businesses run targeted marketing and retention campaigns based on customer purchase behaviour.

## Tech Stack
- Python
- Pandas, NumPy
- Scikit-Learn
- Matplotlib, Seaborn
- Jupyter Notebook

## Project Steps
1. Load and clean the Online Retail dataset.
2. Engineer RFM features for each customer.
3. Scale features using StandardScaler.
4. Use the Elbow Method to choose optimal K.
5. Apply K-Means clustering to segment customers.
6. Label segments (VIP, Loyal, At-Risk, Occasional).
7. Export final RFM + segment table to `outputs/rfm_segments.csv`.

## File Structure
- `data/` – Online Retail dataset (Excel file)
- `notebooks/` – Jupyter notebook: customer_segmentation_rfm_kmeans.ipynb
- `outputs/` – rfm_segments.csv (final segmented customers)
- `src/` – (optional) scripts or helper functions
- `README.md` – Project documentation

## How to Run
```bash
pip install -r requirements.txt
jupyter notebook

