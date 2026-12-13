# ==============================================================================
# DATA-DRIVEN HR ANALYTICS: Workforce Modeling and Econometric Strategies
# Author: Macit Seckin Pasalioglu | License: MIT
# Model: HR-Laffer Curve & Toxic Surveillance Threshold
# Required Excel Columns: Monitoring_Hours, Engagement_Score
# ==============================================================================
import os
import numpy as np
import pandas as pd
import statsmodels.api as sm

print("--- HR-Laffer Curve & Toxic Surveillance Threshold ---")
if os.path.exists("company_data.xlsx"):
    df = pd.read_excel("company_data.xlsx")
    print("Loaded 'company_data.xlsx' successfully. Rows:", len(df))
else:
    print("Running built-in corporate benchmark simulation dataset (n=100)...")
    np.random.seed(42)
    df = pd.DataFrame({
        "Monitoring_Hours": np.random.uniform(10, 80, 100),
        "Engagement_Score": np.random.uniform(50, 98, 100)
    })

X = sm.add_constant(df["Monitoring_Hours"])
y = df["Engagement_Score"]
model = sm.OLS(y, X).fit()
print(model.summary())
