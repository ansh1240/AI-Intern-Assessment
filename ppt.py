import pandas as pd

# 1. Read CSV file
try:
    df = pd.read_csv("task_logs.csv")
    print("CSV loaded successfully!\n")
except FileNotFoundError:
    print("Error: 'task_logs.csv' not found.")
    exit()

# 2. Clean data
df = df.dropna()                                # remove missing rows
df['duration_min'] = pd.to_numeric(df['duration_min'], errors='coerce')  # convert to number
df = df[df['duration_min'] > 0]                 # remove negatives

# 3. Calculate summaries
user_summary = df.groupby('user')['duration_min'].sum().reset_index()
task_summary = df.groupby('task_type')['duration_min'].sum().reset_index()
top3_tasks = task_summary.sort_values(by='duration_min', ascending=False).head(3)

# 4. Show results
print("Total Time per User:\n", user_summary, "\n")
print("Total Time per Task Type:\n", task_summary, "\n")
print("Top 3 Task Types by Total Time:\n", top3_tasks, "\n")

# 5. Save summaries
user_summary.to_csv("user_summary.csv", index=False)
task_summary.to_csv("task_summary.csv", index=False)
top3_tasks.to_csv("top3_tasks.csv", index=False)

print("Reports saved successfully!")
