# 🔐 User Authentication Behavior Analytics Dashboard

An end-to-end analytics system that simulates 15,000+ login events, analyzes user behavior using Python & Pandas, and visualizes insights through an interactive Streamlit dashboard to monitor trends and detect suspicious activity.

---

## 🚀 Features

- Generated 15,000+ synthetic authentication logs (users, timestamps, devices, attempts, success/failure)
- Computed KPIs: success rate, average attempts, peak login hours
- Detected suspicious users using failure-based anomaly rules
- Built interactive dashboard with filters and real-time charts using Streamlit
- Automated full pipeline: data → analysis → visualization → dashboard

---

## 📊 Dashboard Preview

### Main Dashboard
![Main](screenshots/dashboard_main.png)

### Filter Interaction
![Filter](screenshots/filter_demo.png)

### Suspicious Users Detection
![Anomaly](screenshots/anomaly_detection.png)

---

## 🛠 Tech Stack

- Python
- Pandas
- Matplotlib / Seaborn
- Streamlit

---

## ▶️ How to Run

```bash
pip install -r requirements.txt
python -m streamlit run src/dashboard.py
