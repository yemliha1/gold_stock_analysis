import matplotlib.pyplot as plt
import pandas as pd

df = pd.read_csv("gold_stock.csv", header=2)
df.columns = ["Date", "Close", "High", "Low", "Open", "Volume"][ : len(df.columns)]

df["Date"] = pd.to_datetime(df["Date"], errors="coerce")
df.dropna(subset=["Date"], inplace=True)  
df.set_index("Date", inplace=True)

for col in ["Close", "High", "Low", "Open", "Volume"]:
    if col in df.columns:
        df[col] = pd.to_numeric(df[col], errors="coerce")
df.dropna(inplace=True)

plt.style.use("seaborn-v0_8-darkgrid")
plt.figure(figsize=(14, 7))
plt.plot(df.index, df["Close"],label="Kapanış Fiyatı (Close)", color="#1f77b4", linewidth=1.5,)

df["MA50"] = df["Close"].rolling(window=50).mean()
plt.plot( df.index,df["MA50"],label="50 Günlük Hareketli Ortalama",color="#ff7f0e",linestyle="--",)

plt.title("Altın Fiyatları Zaman Serisi Analizi", fontsize=16, fontweight="bold")
plt.xlabel("Tarih", fontsize=12)
plt.ylabel("Fiyat", fontsize=12)
plt.legend(fontsize=12)
plt.grid(True)
plt.tight_layout()
plt.savefig("gold_plot.png", dpi=300)
print("Grafik başarıyla kaydedildi!")
plt.show()