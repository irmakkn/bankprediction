# main.py
import os
import pandas as pd

from file_reader_lvl1.reader import read_file
from data_converter_lvl1.converter import to_csv, to_json
from outlier_detection_lvl1.outlier import detect_outliers_iqr
from eda_lvl1.scaling import minmax_scale, standard_scale
from eda_lvl1.correlation import plot_correlation
from eda_lvl1.histogram import plot_histogram
from eda_lvl1.boxplot import plot_box

# 0️⃣ Çalışma dizinini ve dosya listesini kontrol et
print("Current working directory:", os.getcwd())
print("Files in working directory:", os.listdir())

# 1️⃣ Dosyaları oku (CSV olduğu için read_csv)
df_train = pd.read_csv("train.csv")
df_test = pd.read_csv("test.csv")

# 2️⃣ Train ve Test birleştir
df = pd.concat([df_train, df_test], ignore_index=True)
print("Birleştirilmiş veri önizleme:")
print(df.head())

# 3️⃣ Format dönüştür (Excel ve JSON olarak kaydet)
to_csv(df, "veri_birlesik.xlsx")
to_json(df, "veri_birlesik.json")
print("Veri CSV ve JSON olarak kaydedildi.")

# 4️⃣ Aykırı değer tespiti (sayısal sütunlar)
numerical_cols = df.select_dtypes(include=['int64', 'float64']).columns.tolist()
for col in numerical_cols:
    outliers = detect_outliers_iqr(df, col)
    print(f"\n{col} sütunundaki aykırı değerler:\n", outliers)

# 5️⃣ Normalizasyon / Standartlaştırma
# CSV’deki sütun isimlerini doğru yazıyoruz
for col in ["Balance", "EstimatedSalary"]:
    df = minmax_scale(df, col)
    df = standard_scale(df, col)

print("\nBalance ve EstimatedSalary sütunları normalize/standartlaştırıldı:\n", df[["Balance", "EstimatedSalary"]].head())

# 6️⃣ Basit EDA özetleri
# Sadece sayısal sütunları seçiyoruz
numerical_df = df.select_dtypes(include=['int64', 'float64'])

# Korelasyon matrisi
print("\nKorelasyon matrisi:\n", numerical_df.corr())

# Eğer korelasyon grafiği çiziyorsan
import seaborn as sns
import matplotlib.pyplot as plt

plt.figure(figsize=(12,10))
sns.heatmap(numerical_df.corr(), annot=True, fmt=".2f", cmap="coolwarm")
plt.title("Sayısal Sütunların Korelasyon Matrisi")
plt.show()

# 7️⃣ Histogram ve boxplotlar
for col in ["Balance", "EstimatedSalary"]:
    plot_histogram(df, col)
    plot_box(df, col)
