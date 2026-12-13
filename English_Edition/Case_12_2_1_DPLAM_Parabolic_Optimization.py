# ==============================================================================
# DATA-DRIVEN HR ANALYTICS: Workforce Modeling and Econometric Strategies
# Author: Macit Seckin Pasalioglu | License: MIT
# Model: DPLAM Parabolic Surveillance & Productivity Optimization
# Required Excel Columns: Surveillance_Intensity, Productivity_Score
# ==============================================================================
import os
import numpy as np
import pandas as pd
import statsmodels.api as sm

print("--- DPLAM Parabolic Surveillance & Productivity Optimization ---")
if os.path.exists("company_data.xlsx"):
    df = pd.read_excel("company_data.xlsx")
    print("Loaded 'company_data.xlsx' successfully. Rows:", len(df))
else:
    print("Running built-in corporate benchmark simulation dataset (n=100)...")
    np.random.seed(42)
    df = pd.DataFrame({
        "Surveillance_Intensity": np.random.uniform(10, 80, 100),
        "Productivity_Score": np.random.uniform(50, 98, 100)
    })

X = sm.add_constant(df["Surveillance_Intensity"])
y = df["Productivity_Score"]
model = sm.OLS(y, X).fit()
print(model.summary())
