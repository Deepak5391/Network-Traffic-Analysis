# 🌐 Network Traffic Analysis & Congestion Prediction System

## 📌 Project Overview
The Network Traffic Analysis & Congestion Prediction System is a Python-based mini project designed to analyze network traffic data, visualize network performance, and predict network congestion using Machine Learning.

The project uses a Streamlit dashboard to display network statistics, graphs, and congestion predictions.

## 🎯 Objectives
- Analyze network traffic data.
- Clean and preprocess network datasets.
- Visualize download and upload traffic.
- Analyze network latency and packet loss.
- Predict network congestion using a Random Forest Classifier.
- Provide an interactive dashboard using Streamlit.

## 🛠️ Technologies Used
- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Streamlit
- Joblib

## 📂 Project Structure

```text
network_traffic_analysis/
│
├── dataset/
│   ├── network_traffic.csv
│   └── cleaned_network_traffic.csv
│
├── graphs/
│   ├── download_traffic.png
│   ├── upload_traffic.png
│   ├── latency.png
│   └── packet_loss.png
│
├── models/
│   └── congestion_model.pkl
│
├── analysis.py
├── train_model.py
├── app.py
└── README.md
```

## ⚙️ Features
1. Dataset Loading and Analysis
2. Data Cleaning
3. Network Traffic Visualization
4. Machine Learning Model Training
5. Network Congestion Prediction
6. Interactive Streamlit Dashboard
7. CSV Dataset Upload

## 🚀 Installation and Execution

### Step 1: Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_LINK
```

### Step 2: Open the Project Folder

```bash
cd network_traffic_analysis
```

### Step 3: Create Virtual Environment

```bash
python -m venv venv
```

### Step 4: Activate Virtual Environment

For Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### Step 5: Install Required Libraries

```bash
pip install pandas numpy matplotlib seaborn scikit-learn streamlit joblib
```

### Step 6: Run Data Analysis

```bash
python analysis.py
```

### Step 7: Train the Machine Learning Model

```bash
python train_model.py
```

### Step 8: Run the Streamlit Dashboard

```bash
python -m streamlit run app.py
```

## 📊 Dashboard
The dashboard provides:
- Total network traffic records
- Average network latency
- Average packet loss
- Download traffic graph
- Upload traffic graph
- Network latency graph
- Packet loss graph
- Congestion prediction

## 🤖 Machine Learning
The project uses the Random Forest Classifier to classify network congestion into:

- Low Congestion
- High Congestion

The current demonstration dataset contains 10 sample records. Congestion labels are generated using predefined latency and packet-loss thresholds. Therefore, model predictions are for educational demonstration and should not be considered validated real-world forecasts.

## 🔮 Future Scope
- Use larger real-world network traffic datasets.
- Improve prediction accuracy through better training data.
- Add real-time network monitoring.
- Add more machine learning algorithms.
- Improve dashboard functionality.

## 👨‍💻 Project Information
**Project Name:** Network Traffic Analysis & Congestion Prediction System

**Project Type:** Mini Project

**Domain:** Computer Networks / Machine Learning

**Language:** Python

---

*Developed as an academic mini project.*
