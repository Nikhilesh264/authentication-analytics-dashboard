import pandas as pd

# load dataset
import os

base_dir = os.path.dirname(os.path.dirname(__file__))
data_path = os.path.join(base_dir, "data", "raw_logs.csv")

df = pd.read_csv(data_path)


print("\n===== BASIC INFO =====")
print(df.info())

print("\n===== FIRST 5 ROWS =====")
print(df.head())


# -------------------------
# KPIs (analyst thinking)
# -------------------------

total_logins = len(df)
success_rate = df["success"].mean() * 100
avg_attempts = df["attempt_number"].mean()
avg_time = df["verification_time"].mean()

print("\n===== KPIs =====")
print(f"Total Logins: {total_logins}")
print(f"Success Rate: {success_rate:.2f}%")
print(f"Average Attempts: {avg_attempts:.2f}")
print(f"Avg Verification Time: {avg_time:.2f}s")


# -------------------------
# Behavior analysis
# -------------------------

print("\n===== Device Usage =====")
print(df["device"].value_counts())

print("\n===== Location Distribution =====")
print(df["location"].value_counts())


# -------------------------
# Fraud detection logic
# -------------------------

failed_users = (
    df[df["success"] == 0]
    .groupby("user_id")
    .size()
    .sort_values(ascending=False)
)

print("\n===== Top Suspicious Users (most failures) =====")
print(failed_users.head(10))
