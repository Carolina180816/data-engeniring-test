import duckdb
import pandas as pd
from datetime import datetime
import requests

# 1. Obtener datos desde el webhook de n8n
url = "https://krito180816.app.n8n.cloud/webhook-test/get-ads-data"
response = requests.get(url)

# 2. Verificar respuesta
if response.status_code != 200:
    raise Exception(f"Error al obtener datos: {response.status_code}")

# 3. Convertir JSON a DataFrame
df = pd.DataFrame([response.json()])
df['date'] = pd.to_datetime(df['date'])

df["load_date"] = datetime.now()
df["source_file_name"] = "ads_spend.csv"

con = duckdb.connect("ads.duckdb")

con.execute("""
CREATE TABLE IF NOT EXISTS fact_ads (
  date DATE,
  platform TEXT,
  account TEXT,
  campaign TEXT,
  country TEXT,
  device TEXT,
  spend DOUBLE,
  clicks BIGINT,
  impressions BIGINT,
  conversions BIGINT,
  load_date TIMESTAMP,
  source_file_name TEXT
);
""")

con.register("df_view", df)
con.execute("INSERT INTO fact_ads SELECT * FROM df_view;")

result = con.execute("""
SELECT COUNT(*) AS total_rows,
       MIN(load_date) AS first_load,
       MAX(load_date) AS last_load
FROM fact_ads;
""").fetchdf()

print("\n✅ Persistence Verification:")
print(result)
