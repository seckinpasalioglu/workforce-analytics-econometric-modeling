# ==============================================================================
# DATA-DRIVEN HR ANALYTICS: 45 Applied Operational Simulations
# Author: Macit Seckin Pasalioglu | License: MIT
# Case 31: Manager 1on1 Meeting Quality and Goal Attainment
# Required Excel Columns: Input_Metric, Outcome_Metric
# ==============================================================================
import os
import numpy as np
import pandas as pd
import statsmodels.api as sm

print("--- Case 31: Manager 1on1 Meeting Quality and Goal Attainment ---")
if os.path.exists("company_data.xlsx"):
    df = pd.read_excel("company_data.xlsx")
else:
    np.random.seed(31)
    x_val = np.linspace(5, 50, 60)
    y_val = 45.0 + 0.85 * x_val + np.random.normal(0, 3.5, 60)
    df = pd.DataFrame({"Input_Metric": x_val, "Outcome_Metric": y_val})

X = sm.add_constant(df.iloc[:, 0])
y = df.iloc[:, 1]
res = sm.OLS(y, X).fit()
print(f"Intercept (b0): {res.params.iloc[0]:.4f} | Slope (b1): {res.params.iloc[1]:.4f} | R-Squared: {res.rsquared:.4f} | p-value: {res.pvalues.iloc[1]:.4e}")
