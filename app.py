
import streamlit as st
import pandas as pd
import joblib

import matplotlib.pyplot as plt

# Page configuration
st.set_page_config(
    page_title="Network Traffic Analysis",
    page_icon="🌐",
    layout="wide"
)

# Load data and model
df = pd.read_csv("dataset/cleaned_network_traffic.csv")
model = joblib.load("models/congestion_model.pkl")


# CSV DATASET UPLOAD

st.sidebar.subheader("Upload Network Dataset")

uploaded_file = st.sidebar.file_uploader(
    "Upload CSV File",
    type=["csv"]
)

required_columns = [
    "time",
    "upload_mb",
    "download_mb",
    "latency_ms",
    "packet_loss"
]

if uploaded_file is not None:
    try:
        uploaded_df = pd.read_csv(uploaded_file)

        if all(col in uploaded_df.columns for col in required_columns):
            df = uploaded_df.copy()
            st.sidebar.success("Dataset uploaded successfully!")
        else:
            st.sidebar.error("Invalid CSV columns!")

    except Exception as e:
        st.sidebar.error(f"Error reading CSV: {e}")


# Title
st.title("🌐 Network Traffic Analysis & Congestion Prediction")
st.write("Monitor network traffic and predict congestion.")

# Sidebar
st.sidebar.header("Network Settings")

# Metrics
col1, col2, col3 = st.columns(3)

col1.metric("Total Records", len(df))
col2.metric("Average Latency", f"{df['latency_ms'].mean():.2f} ms")
col3.metric("Average Packet Loss", f"{df['packet_loss'].mean():.2f}%")

st.divider()

# Dataset
st.subheader("Network Traffic Dataset")
st.dataframe(df, use_container_width=True)


# NETWORK TRAFFIC GRAPHS

st.subheader("Network Traffic Analysis")

# Download Traffic
fig, ax = plt.subplots(figsize=(10, 4))
ax.plot(df["time"], df["download_mb"], marker="o")
ax.set_title("Download Traffic")
ax.set_xlabel("Time")
ax.set_ylabel("Download (MB)")
ax.grid(True)
plt.xticks(rotation=45)
st.pyplot(fig)
plt.close()

# Upload Traffic
fig, ax = plt.subplots(figsize=(10, 4))
ax.plot(df["time"], df["upload_mb"], marker="o")
ax.set_title("Upload Traffic")
ax.set_xlabel("Time")
ax.set_ylabel("Upload (MB)")
ax.grid(True)
plt.xticks(rotation=45)
st.pyplot(fig)
plt.close()

# Network Latency
fig, ax = plt.subplots(figsize=(10, 4))
ax.plot(df["time"], df["latency_ms"], marker="o")
ax.set_title("Network Latency")
ax.set_xlabel("Time")
ax.set_ylabel("Latency (ms)")
ax.grid(True)
plt.xticks(rotation=45)
st.pyplot(fig)
plt.close()

# Packet Loss
fig, ax = plt.subplots(figsize=(10, 4))
ax.bar(df["time"], df["packet_loss"])
ax.set_title("Packet Loss")
ax.set_xlabel("Time")
ax.set_ylabel("Packet Loss (%)")
plt.xticks(rotation=45)
st.pyplot(fig)
plt.close()


# Prediction section
st.divider()
st.subheader("🔮 Congestion Prediction")

upload = st.number_input(
    "Upload Traffic (MB)",
    min_value=0.0,
    value=50.0
)

download = st.number_input(
    "Download Traffic (MB)",
    min_value=0.0,
    value=150.0
)

if st.button("Predict Network Congestion"):

    prediction = model.predict([[upload, download]])[0]

    if prediction == 1:
        st.error("High Congestion Detected!")
    else:
        st.success("Low Congestion Detected!")

st.caption("Mini Project | Network Traffic Analysis System")
