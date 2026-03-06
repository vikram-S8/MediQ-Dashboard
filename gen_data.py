import pandas as pd
import numpy as np
import os

# Create data directory if it doesn't exist
os.makedirs("data", exist_ok=True)

# Generate mock data
np.random.seed(42)
num_records = 500

departments = ["Emergency", "Cardiology", "Neurology", "Orthopedics", "Pediatrics", "Oncology"]
staff = ["Dr. Smith", "Dr. Patel", "Dr. Garcia", "Dr. Lee", "Nurse Joy", "Nurse Ratched", "Dr. House", "Dr. Grey"]
priorities = ["High", "Medium", "Low"]
statuses = ["Pending", "Resolved"]

data = {
    "Request ID": range(1, num_records + 1),
    "Department": np.random.choice(departments, num_records),
    "Staff": np.random.choice(staff, num_records),
    "Priority": np.random.choice(priorities, num_records, p=[0.2, 0.5, 0.3]),
    "Status": np.random.choice(statuses, num_records, p=[0.3, 0.7]),
    "Hour": np.random.randint(0, 24, num_records),
}

df = pd.DataFrame(data)

# Add resolution time only for resolved cases
# Base it somewhat on priority and department for realistic looking charts
df["Resolution Time (Hours)"] = np.where(
    df["Status"] == "Resolved",
    np.abs(np.random.normal(loc=4.0, scale=2.0, size=num_records)),
    np.nan
)

# Tweak emergency high priority to be resolved faster usually
mask_high_res = (df["Priority"] == "High") & (df["Status"] == "Resolved")
df.loc[mask_high_res, "Resolution Time (Hours)"] = np.abs(np.random.normal(loc=2.0, scale=1.0, size=mask_high_res.sum()))

df.to_csv("data/hospital data.csv", index=False)
print("Successfully generated data/hospital data.csv with", num_records, "records.")
