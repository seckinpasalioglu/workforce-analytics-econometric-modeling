import numpy as np
import pandas as pd
import statsmodels.api as sm

# Gerekli Excel Sütunları: Magaza_ID, Baski_Gozetim_Skoru, Net_Operasyonel_Kar
veri = {
    'Magaza_ID': list(range(1, 6)),
    'Baski_Gozetim_Skoru': [20.0, 45.0, 65.0, 80.0, 95.0],
    'Net_Operasyonel_Kar': [104.0, 218.0, 300.0, 284.0, 222.0]
}
df = pd.DataFrame(veri)

X = np.column_stack((df['Baski_Gozetim_Skoru'], df['Baski_Gozetim_Skoru']**2))
X = sm.add_constant(X)
y = df['Net_Operasyonel_Kar']

model = sm.OLS(y, X).fit()
b0, b1, b2 = model.params.iloc[0], model.params.iloc[1], model.params.iloc[2]

vertex_puan = -b1 / (2 * b2)
maksimum_kar = b2 * (vertex_puan**2) + b1 * vertex_puan + b0

print("======================================================")
print("   VERİ ODAKLI İK ANALİTİĞİ - İK-LAFFER EĞRİSİ")
print("======================================================")
print(f"MODELİN AÇIKLAYICILIK GÜCÜ (R-Kare): %{model.rsquared*100:.1f}")
print(f"Optimum Gözetim Sınırı (Vertex): {vertex_puan:.2f} Puan")
print(f"Zirve Noktadaki Maksimum Şube Kârı: {maksimum_kar:.2f} Bin TL")
print("======================================================")
