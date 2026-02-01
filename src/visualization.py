import pandas as pd
import os
import matplotlib.pyplot as plt
import seaborn as sns

base_dir = os.path.dirname(os.path.dirname(__file__))
data_path = os.path.join(base_dir, "data", "raw_logs.csv")

df = pd.read_csv(data_path)
df["timestamp"] = pd.to_datetime(df["timestamp"])
df["hour"] = df["timestamp"].dt.hour

sns.set_style("whitegrid")

fig, axes = plt.subplots(3, 3, figsize=(15, 12))


# 1 device usage
df["device"].value_counts().plot(kind="bar", ax=axes[0,0])
axes[0,0].set_title("Device Usage")

# 2 success vs failure
df["success"].value_counts().plot(kind="bar", ax=axes[0,1])
axes[0,1].set_title("Success vs Failure")

# 3 verification time
sns.histplot(df["verification_time"], bins=30, ax=axes[0,2])
axes[0,2].set_title("Verification Time")

# 4 attempts
sns.histplot(df["attempt_number"], bins=5, ax=axes[1,0])
axes[1,0].set_title("Attempts")

# 5 hourly traffic
df["hour"].value_counts().sort_index().plot(ax=axes[1,1])
axes[1,1].set_title("Hourly Logins")

# 6 location
df["location"].value_counts().plot(kind="bar", ax=axes[1,2])
axes[1,2].set_title("Location Distribution")

# 7 suspicious users
failed = df[df["success"] == 0].groupby("user_id").size().sort_values(ascending=False).head(10)
failed.plot(kind="bar", ax=axes[2,0])
axes[2,0].set_title("Top Failed Users")

# hide extra plots
axes[2,1].axis("off")
axes[2,2].axis("off")

plt.tight_layout()
plt.show()
