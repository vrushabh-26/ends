# Import Libraries
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler

df = pd.read_csv(r"C:\Users\rutuja\OneDrive\Documents\Mall_Customers.csv")

# Display Dataset
print("First 5 Rows of Dataset")
print(df.head())


df.rename(columns={
    'Annual Income (k$)': 'Income',
    'Spending Score (1-100)': 'SpendingScore'
}, inplace=True)


X = df[['Income', 'SpendingScore']]
scaler = StandardScaler()

X_scaled = scaler.fit_transform(X)


wcss = []

for i in range(1, 11):
    
    kmeans = KMeans(
        n_clusters=i,
        init='k-means++',
        random_state=42
    )
    
    kmeans.fit(X_scaled)
    
    wcss.append(kmeans.inertia_)


plt.figure(figsize=(8,5))
plt.plot(range(1,11), wcss, marker='o')
plt.title("Elbow Method")
plt.xlabel("Number of Clusters")
plt.ylabel("WCSS")
plt.show()

kmeans = KMeans(
    n_clusters=5,
    init='k-means++',
    random_state=42
)

# Predict Clusters
df['Cluster'] = kmeans.fit_predict(X_scaled)

print("\nClustered Dataset")
print(df.head())

plt.figure(figsize=(8,6))

plt.scatter(
    df['Income'],
    df['SpendingScore'],
    c=df['Cluster'],
    cmap='viridis',
    s=100
)

# Plot Cluster Centers
centers = scaler.inverse_transform(kmeans.cluster_centers_)

plt.scatter(
    centers[:,0],
    centers[:,1],
    s=300,
    c='red',
    marker='X',
    label='Centroids'
)

plt.title("Financial Market Segmentation")
plt.xlabel("Annual Income")
plt.ylabel("Spending Score")
plt.legend()

plt.show()