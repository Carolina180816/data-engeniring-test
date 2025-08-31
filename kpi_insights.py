import duckdb
import pandas as pd
import matplotlib.pyplot as plt

# Connect to DuckDB database
con = duckdb.connect("ads.duckdb")

# Load SQL query from file
with open("sql/kpi_default.sql", "r") as f:
    query = f.read()

# Execute query and fetch results
df = con.execute(query).fetchdf()

# Replace missing values with zero to ensure chart renders
df.fillna(0, inplace=True)

# Round values for cleaner display
df = df.round(2)

# Define KPI labels
labels = ['Spend', 'Conversions', 'CAC', 'ROAS']

# Extract current and previous period values
current = [
    df.loc[0, 'spend_cur'],
    df.loc[0, 'conv_cur'],
    df.loc[0, 'cac_cur'],
    df.loc[0, 'roas_cur']
]

previous = [
    df.loc[0, 'spend_prev'],
    df.loc[0, 'conv_prev'],
    df.loc[0, 'cac_prev'],
    df.loc[0, 'roas_prev']
]

# Set up bar chart parameters
x = range(len(labels))
width = 0.35

# Create the bar chart
fig, ax = plt.subplots(figsize=(8, 5))
ax.bar([i - width/2 for i in x], previous, width, label='Previous', color='gray')
ax.bar([i + width/2 for i in x], current, width, label='Current', color='blue')

# Add labels and title
ax.set_ylabel('Value')
ax.set_title('KPI Comparison: Last 30 Days vs Previous 30 Days')
ax.set_xticks(list(x))
ax.set_xticklabels(labels)
ax.legend()

# Final layout adjustments
plt.tight_layout()
plt.show()
