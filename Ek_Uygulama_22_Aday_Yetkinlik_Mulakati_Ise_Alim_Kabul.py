import numpy as np
import pandas as pd
import statsmodels.api as sm

# Uygulama 22: Aday Yetkinlik Mülakatı ve İşe Alım Kabul Skoru (Logit)
np.random.seed(22)
n = 150
mulakat_skoru = np.random.uniform(40, 98, n)
log_odds = -6.5 + 0.095 * mulakat_skoru
olasilik = 1 / (1 + np.exp(-log_odds))
teklif_kabul = np.random.binomial(1, olasilik)

df = pd.DataFrame(
    {"Mulakat_Skoru": mulakat_skoru, "Teklif_Kabul": teklif_kabul}
)
X = sm.add_constant(df["Mulakat_Skoru"])
model = sm.Logit(df["Teklif_Kabul"], X).fit(disp=False)

print("==========================================================")
print("UYGULAMA 22: ADAY YETKİNLİK MÜLAKATI VE İŞE ALIM KABUL SKORU")
print("==========================================================")
print(model.summary().tables[1])
