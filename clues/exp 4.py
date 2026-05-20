# Import Libraries
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler

# ---------------------------------------------------
# Create Sample Financial Dataset
# ---------------------------------------------------

data = {
    'CustomerID': [1,2,3,4,5,6,7,8,9,10],
    
    'Income': [25000, 40000, 50000, 80000, 20000,
               90000, 100000, 30000, 70000, 60000],
    
    'SpendingScore': [30, 60, 50, 90, 20,
                      95, 98, 40, 85, 75],
    
    'TransactionFrequency': [5, 12, 10, 20, 3,
                             25, 30, 7, 18, 15]
}

df = pd.DataFrame(data)
print("Financial Dataset")
print(df)

# ---------------------------------------------------
# Select Features for Clustering
# ---------------------------------------------------

X = df[['Income', 'SpendingScore', 'TransactionFrequency']]

# ---------------------------------------------------
# Normalize the Data
# ---------------------------------------------------

scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# ---------------------------------------------------
# Elbow Method
# ---------------------------------------------------

wcss = []
for i in range(1, 11):
    kmeans = KMeans(n_clusters=i, random_state=42)
    kmeans.fit(X_scaled)
    wcss.append(kmeans.inertia_)

plt.plot(range(1,11), wcss, marker='o')
plt.title("Elbow Method")
plt.xlabel("Number of Clusters")
plt.ylabel("WCSS")
plt.legend()                                                          
plt.show()

# ---------------------------------------------------
# Apply K-Means Clustering
# ---------------------------------------------------

kmeans = KMeans(n_clusters=4, random_state=42)
df['Cluster'] = kmeans.fit_predict(X_scaled)

print("\nClustered Financial Data")
print(df)

# ---------------------------------------------------
# Visualization of Clusters (with Legend)          ✅ Modified
# ---------------------------------------------------

colors      = ['blue', 'green', 'purple', 'yellow']
cluster_names = ['Budget Savers', 'Developing Customers',
                 'Moderate Engagers', 'Premium Spenders']

for i in range(4):
    mask = df['Cluster'] == i
    plt.scatter(df.loc[mask, 'Income'],
                df.loc[mask, 'SpendingScore'],
                c=colors[i], label=cluster_names[i],
                s=100)

plt.title("Financial Market Segmentation")
plt.xlabel("Income")
plt.ylabel("Spending Score")
plt.legend(title="Clusters", loc='upper left')   # ✅ Legend added
plt.show()