import pandas as pd


def build_context(df):

    total_requests = len(df)

    pending = df[df["Status"] == "Pending"].shape[0]

    resolved = df[df["Status"] == "Resolved"].shape[0]

    # find resolution column automatically
    resolution_col = None

    for col in df.columns:
        if "resolve" in col.lower():
            resolution_col = col
            break

    if resolution_col:
        avg_resolution = df[resolution_col].mean()
    else:
        avg_resolution = "Unknown"

    dept_load = df["Department"].value_counts().to_dict()

    staff_load = df["Staff"].value_counts().to_dict()

    priority_dist = df["Priority"].value_counts().to_dict()

    context = f"""
Hospital Operations Summary

Total Requests: {total_requests}
Pending Cases: {pending}
Resolved Cases: {resolved}
Average Resolution Time: {avg_resolution}

Department Workload:
{dept_load}

Staff Workload:
{staff_load}

Priority Distribution:
{priority_dist}
"""

    return context
