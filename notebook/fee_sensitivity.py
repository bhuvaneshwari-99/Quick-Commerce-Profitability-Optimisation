# Paste into a new cell at the end of quick_comm_1.ipynb (needs df_clean).
# Assumption: a share of the customers who would pay a fee cancel the order,
# and those cancellations are spread randomly across the charged orders.
import numpy as np
import pandas as pd

order = df_clean["Order_Value"]
km = df_clean["Distance_Km"]
profit = df_clean["Profit"]

scenarios = {
    "Rs20 below Rs150": np.where(order < 150, 20, 0),
    "Rs20 below Rs299": np.where(order < 299, 20, 0),
    "Distance fee": np.select([km.between(5, 10), km > 10], [10, 20], default=0),
}

rows = []
for name, fee in scenarios.items():
    charged = fee > 0
    current = profit[charged].sum()      # what these orders earn today
    fees = fee[charged].sum()            # extra fee money if nobody leaves
    row = {"Scenario": name, "Orders charged": int(charged.sum())}

    for drop in [0, 0.05, 0.10, 0.20]:
        change = (1 - drop) * (current + fees) - current
        row[f"Change at {drop:.0%} drop (Rs lakh)"] = round(change / 1e5, 1)

    # Share of charged orders that can be lost before the fee stops paying off
    if current > 0:
        row["Break-even drop %"] = round(100 * fees / (current + fees), 1)
    else:
        row["Break-even drop %"] = "never (these orders lose money today)"
    rows.append(row)

comparison = pd.DataFrame(rows)
comparison.to_csv("pricing_scenario_comparison.csv", index=False)
print(comparison.T)
