# ==============================================================================
# DATA-DRIVEN HR ANALYTICS: Workforce Modeling and Econometric Strategies
# Author: Macit Seckin Pasalioglu | License: MIT
# Model: Workforce Managers Index (WMI) Macro Modeling
# Required Excel Columns: Hiring_Index, Overtime_Index, Attrition_Index
# ==============================================================================
import os
import numpy as np
import pandas as pd
import statsmodels.api as sm

print("--- Workforce Managers Index (WMI) Macro Modeling ---")
if os.path.exists("company_data.xlsx"):
    df = pd.read_excel("company_data.xlsx")
    print("Loaded 'company_data.xlsx' successfully. Rows:", len(df))
else:
    print("Running built-in corporate benchmark simulation dataset (n=100)...")
    np.random.seed(42)
    df = pd.DataFrame({
        "Hiring_Index": np.random.uniform(10, 80, 100),
        "Attrition_Index": np.random.uniform(50, 98, 100)
    })

X = sm.add_constant(df["Hiring_Index"])
y = df["Attrition_Index"]
model = sm.OLS(y, X).fit()
print(model.summary())
