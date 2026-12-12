import pandas as pd
import plotly.express as px

# Keep the CSV in the same folder as this script, or change this path.
df = pd.read_csv("telco_customer_churn.csv")

# Convert TotalCharges to numeric; blank strings become NaN.
df["TotalCharges"] = pd.to_numeric(df["TotalCharges"], errors="coerce")
df["TotalCharges"] = df["TotalCharges"].fillna(df["tenure"] * df["MonthlyCharges"])

df["TenureGroup"] = pd.cut(
    df["tenure"],
    bins=[-1, 12, 24, 36, 48, 60, 72],
    labels=["0-12 months", "13-24 months", "25-36 months",
            "37-48 months", "49-60 months", "61-72 months"]
)
df["ChurnFlag"] = (df["Churn"] == "Yes").astype(int)

total = len(df)
churned = int(df["ChurnFlag"].sum())
print(f"Total customers: {total:,}")
print(f"Churned customers: {churned:,}")
print(f"Churn rate: {churned / total:.2%}")

# Churn rate by contract
contract = df.groupby("Contract")["ChurnFlag"].mean().sort_values(ascending=False)
print("\nChurn rate by contract:\n", contract)

# Tenure cohort retention matrix (snapshot-based)
cohort = df.groupby("TenureGroup", observed=False).agg(
    Customers=("customerID", "count"),
    Churned=("ChurnFlag", "sum")
)
cohort["RetentionRate"] = 1 - cohort["Churned"] / cohort["Customers"]
print("\nTenure cohort retention:\n", cohort)

fig = px.bar(contract.reset_index(), x="Contract", y="ChurnFlag",
             title="Churn rate by contract", labels={"ChurnFlag": "Churn rate"})
fig.update_yaxes(tickformat=".0%")
fig.show()
