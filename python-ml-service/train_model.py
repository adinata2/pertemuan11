import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
import joblib

np.random.seed(42)
data_size = 200

suhu_lingkungan = np.random.uniform(5, 35, data_size)
suhu_tubuh = np.random.uniform(34.0, 37.5, data_size)
detak_jantung = np.random.uniform(50, 100, data_size)

target = []
for i in range(data_size):
    if suhu_tubuh[i] < 35.5 or (suhu_lingkungan[i] < 15 and suhu_tubuh[i] < 36.0):
        target.append(1)
    else:
        target.append(0)

X = np.column_stack((suhu_lingkungan, suhu_tubuh, detak_jantung))
y = np.array(target)

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

joblib.dump(model, "model_hipotermia.pkl")
print("Model berhasil dilatih dan disimpan sebagai model_hipotermia.pkl")