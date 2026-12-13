# ==============================================================================
# DATA-DRIVEN HR ANALYTICS: Workforce Modeling and Econometric Strategies
# Author: Macit Seckin Pasalioglu | License: MIT
# Model: Methodological Control Matrix & 100-Branch Master Dashboard
# Required Excel Columns: Branch_ID, Training_Hours, Turnover_Rate, ROI_Pct
# ==============================================================================
import os
import numpy as np
import pandas as pd
import statsmodels.api as sm

print("--- Methodological Control Matrix & 100-Branch Master Dashboard ---")
if os.path.exists("company_data.xlsx"):
    df = pd.read_excel("company_data.xlsx")
    print("Loaded 'company_data.xlsx' successfully. Rows:", len(df))
else:
    print("Running built-in corporate benchmark simulation dataset (n=100)...")
    np.random.seed(42)
    df = pd.DataFrame({
        "Branch_ID": np.random.uniform(10, 80, 100),
        "ROI_Pct": np.random.uniform(50, 98, 100)
    })

X = sm.add_constant(df["Branch_ID"])
y = df["ROI_Pct"]
model = sm.OLS(y, X).fit()
print(model.summary())
