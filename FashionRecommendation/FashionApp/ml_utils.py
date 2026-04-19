import pandas as pd, pickle

df_fashion = pd.read_csv("models/products_data.csv")
kmeans = pickle.load(open("models/kmeans.pkl","rb"))
scaler = pickle.load(open("models/scaler.pkl","rb"))