# filename: test_connection.py
import pypsql
from pathlib import Path

conn = pypsql.DatabaseConnector(
    db_credential_file='.env'
)

sql_script = """
SELECT *
FROM customers
"""

df = conn.get_data(sql_script)

print(df)

# Calculate and display the mean age
mean_age = df['age'].mean()
print(f"\nMean age of customers: {mean_age:.2f}")