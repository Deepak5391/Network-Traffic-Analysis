import pandas as pd 
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

print("Network Traffic Analysis Porject")
print("All liabraries imported successfully!")


# Load network traffic dataset

df = pd.read_csv("dataset/network_traffic.csv")

print("\nNetwork Traffic Dataset:")
print(df)



# Dataset Overview

print("\nFirst 5 Rows:")
print(df.head())

print("\nDataset Shape:")
print(df.shape)

print("\nColumn Names:")
print(df.columns)

print("\nDataset Information:")
df.info()

print("\nStatistical Summary:")
print(df.describe())

print(df["latency_ms"].mean())

print(df["download_mb"].max())

print(df["upload_mb"].min())

# DATA CLEANING

print("\nMissing Values:")
print(df.isnull().sum())

print("\nDuplicate Rows:")
print(df.duplicated().sum())

# Remove duplicate rows

df = df.drop_duplicates()

# Fill missing numerical values

for col in df.select_dtypes(include="number").columns:
    df[col] = df[col].fillna(df[col].median())

# Save cleaned dataset

df.to_csv("dataset/cleaned_network_traffic.csv", index=False)

print("\nData Cleaning Completed!")
print(df.isnull().sum())
print("\nCleaned Dataset Saved Successfully!")

# DATA VISUALIZATION

import os

os.makedirs("graphs", exist_ok=True)

# Graph 1: Download Traffic

plt.figure(figsize=(10, 5))

plt.plot(df["time"], df["download_mb"], marker="o")

plt.title("Network Download Traffic")
plt.xlabel("Time")
plt.ylabel("Download (MB)")

plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig("graphs/download_traffic.png")
plt.show()


# Graph 2: Upload Traffic

plt.figure(figsize=(10, 5))

plt.plot(df["time"], df["upload_mb"], marker="o")

plt.title("Network Upload Traffic")
plt.xlabel("Time")
plt.ylabel("Upload (MB)")

plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig("graphs/upload_traffic.png")
plt.show()


# Graph 3: Network Latency

plt.figure(figsize=(10, 5))

plt.plot(df["time"], df["latency_ms"], marker="o")

plt.title("Network Latency Analysis")
plt.xlabel("Time")
plt.ylabel("Latency (ms)")

plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig("graphs/latency.png")
plt.show()


# Graph 4: Packet Loss

plt.figure(figsize=(10, 5))

plt.bar(df["time"], df["packet_loss"])

plt.title("Network Packet Loss")
plt.xlabel("Time")
plt.ylabel("Packet Loss (%)")

plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig("graphs/packet_loss.png")
plt.show()

print("All graphs generated successfully!")