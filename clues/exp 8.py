# exp 8
import pandas as pd
import numpy as np

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.preprocessing import StandardScaler

from sklearn.linear_model import LogisticRegression

from sklearn.metrics import accuracy_score
from sklearn.metrics import confusion_matrix
from sklearn.metrics import classification_report

np.random.seed(42)

num_records = 20000

customers = pd.DataFrame({
    'customer_id': np.arange(1, num_records + 1),

    'customer_city': np.random.choice(
        ['Mumbai', 'Delhi', 'Pune', 'Nashik', 'Bangalore'],
        num_records
    )
})

orders = pd.DataFrame({
    'order_id': np.arange(1001, 1001 + num_records),

    'customer_id': customers['customer_id'],

    'order_status': np.random.choice(
        ['delivered', 'shipped', 'processing'],
        num_records
    )
})

payments = pd.DataFrame({
    'order_id': orders['order_id'],

    'payment_value': np.random.normal(
        loc=500,
        scale=300,
        size=num_records
    ).astype(int),

    'payment_installments': np.random.randint(
        1,
        12,
        num_records
    ),

    'payment_type': np.random.choice(
        ['credit_card', 'debit_card', 'upi', 'wallet'],
        num_records
    )
})

payments['payment_value'] = payments['payment_value'].abs()
fraud_indices = np.random.choice(
    num_records,
    50,
    replace=False
)
payments.loc[fraud_indices, 'payment_value'] = np.random.randint(
    3000,
    10000,
    50
)
payments.loc[fraud_indices, 'payment_installments'] = np.random.randint(
    10,
    24,
    50
)
df = orders.merge(
    customers,
    on='customer_id'
)
df = df.merge(
    payments,
    on='order_id'
)
df['fraud'] = np.where(
    df['payment_value'] > 1000,
    1,
    0
)
df = df.dropna()

le = LabelEncoder()

df['payment_type'] = le.fit_transform(
    df['payment_type']
)

X = df[[
    'payment_value',
    'payment_installments',
    'payment_type'
]]

y = df['fraud']
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

scaler = StandardScaler()

X_train = scaler.fit_transform(X_train)
X_test = scaler.transform(X_test)

model = LogisticRegression()
model.fit(X_train, y_train)
y_pred = model.predict(X_test)

print("\nAccuracy :")
print(accuracy_score(y_test, y_pred))

print("\nConfusion Matrix:\n")
print(confusion_matrix(y_test, y_pred))

print("\nClassification Report:\n")
print(classification_report(y_test, y_pred))

print("\nFinal Merged Dataset:\n")

print(df.head(10))

print("\nFraud Transactions:\n")

print(df[df['fraud'] == 1].head(10))