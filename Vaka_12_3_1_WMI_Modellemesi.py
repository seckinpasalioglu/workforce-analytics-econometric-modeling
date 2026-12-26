import numpy as np
import pandas as pd
from sklearn.preprocessing import MinMaxScaler

# Gerekli Excel Sütunları: Donem_Ay, Tufe_Enflasyon, Sektorel_Guven_Endeksi, Sirket_Ici_Memnuniyet
veri = {
    'Donem_Ay': list(range(1, 6)),
    'Tufe_Enflasyon': [20.0, 35.0, 45.0, 55.0, 50.0],
    'Sektorel_Guven_Endeksi': [110.0, 95.0, 80.0, 72.0, 78.0],
    'Sirket_Ici_Memnuniyet': [85.0, 75.0, 60.0, 45.0, 55.0]
}
df = pd.DataFrame(veri)

scaler = MinMaxScaler()
guven_norm = scaler.fit_transform(df[['Sektorel_Guven_Endeksi']]).flatten()
memnuniyet_norm = scaler.fit_transform(df[['Sirket_Ici_Memnuniyet']]).flatten()
enflasyon_norm = scaler.fit_transform(df[['Tufe_Enflasyon']]).flatten()

ham_skor = (guven_norm * 40) + (memnuniyet_norm * 40) - (enflasyon_norm * 20)
df['WMI_Skoru'] = MinMaxScaler(feature_range=(0, 100)).fit_transform(ham_skor.reshape(-1, 1)).flatten()

print("======================================================")
print("   VERİ ODAKLI İK ANALİTİĞİ - WMI ENDEKS RAPORU")
print("======================================================")
for _, row in df.iterrows():
    print(f"Dönem {int(row['Donem_Ay'])} --> WMI Skoru: {row['WMI_Skoru']:.2f}")
print("======================================================")
