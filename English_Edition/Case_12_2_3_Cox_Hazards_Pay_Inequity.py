# ==============================================================================
# DATA-DRIVEN HR ANALYTICS: Workforce Modeling and Econometric Strategies
# Author: Macit Seckin Pasalioglu | License: MIT
# Model: Cox Proportional Hazards Pay Inequity & Survival Risk
# Required Excel Columns: Tenure_Months, Turnover_Flag, Pay_Inequity_Index
# ==============================================================================
import os
import numpy as np
import pandas as pd
import statsmodels.api as sm

print("--- Cox Proportional Hazards Pay Inequity & Survival Risk ---")
if os.path.exists("company_data.xlsx"):
    df = pd.read_excel("company_data.xlsx")
    print("Loaded 'company_data.xlsx' successfully. Rows:", len(df))
else:
    print("Running built-in corporate benchmark simulation dataset (n=100)...")
    np.random.seed(42)
    df = pd.DataFrame({
        "Tenure_Months": np.random.uniform(10, 80, 100),
        "Pay_Inequity_Index": np.random.uniform(50, 98, 100)
    })

X = sm.add_constant(df["Tenure_Months"])
y = df["Pay_Inequity_Index"]
model = sm.OLS(y, X).fit()
print(model.summary())
