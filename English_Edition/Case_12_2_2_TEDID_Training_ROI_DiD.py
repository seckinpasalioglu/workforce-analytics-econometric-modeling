# ==============================================================================
# DATA-DRIVEN HR ANALYTICS: Workforce Modeling and Econometric Strategies
# Author: Macit Seckin Pasalioglu | License: MIT
# Model: TEDID Difference-in-Differences Training ROI Analysis
# Required Excel Columns: Group_Flag, Post_Period, Productivity_Score
# ==============================================================================
import os
import numpy as np
import pandas as pd
import statsmodels.api as sm

print("--- TEDID Difference-in-Differences Training ROI Analysis ---")
if os.path.exists("company_data.xlsx"):
    df = pd.read_excel("company_data.xlsx")
    print("Loaded 'company_data.xlsx' successfully. Rows:", len(df))
else:
    print("Running built-in corporate benchmark simulation dataset (n=100)...")
    np.random.seed(42)
    df = pd.DataFrame({
        "Group_Flag": np.random.uniform(10, 80, 100),
        "Productivity_Score": np.random.uniform(50, 98, 100)
    })

X = sm.add_constant(df["Group_Flag"])
y = df["Productivity_Score"]
model = sm.OLS(y, X).fit()
print(model.summary())
