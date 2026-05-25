import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# ======================
# 1. CARICAMENTO DATI
# ======================
url = "https://raw.githubusercontent.com/microsoft/SQL-Server-Samples/master/samples/databases/adventure-works/dw/AdventureWorksDW.csv"

df = pd.read_csv(url)

print(df.shape)
print(df.info())

# ======================
# 2. PULIZIA BASE
# ======================
print(df.isnull().sum())

# ======================
# 3. VENDITE TOTALI
# ======================
print(df['SalesAmount'].sum())

# ======================
# 4. VENDITE PER CATEGORIA
# ======================
cat = df.groupby('CategoryName')['SalesAmount'].sum()

cat.plot(kind='bar')
plt.title("Vendite per categoria")
plt.show()

# ======================
# 5. TREND TEMPORALE
# ======================
df['OrderDate'] = pd.to_datetime(df['OrderDate'])

trend = df.groupby('OrderDate')['SalesAmount'].sum()

plt.plot(trend.index, trend.values)
plt.title("Trend vendite nel tempo")
plt.show()

# ======================
# 6. OUTLIERS (scatter)
# ======================
plt.scatter(df['OrderQuantity'], df['SalesAmount'])
plt.title("Outliers vendite")
plt.show()