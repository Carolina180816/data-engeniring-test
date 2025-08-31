# 🛠️ Server Installation and Setup

This project exposes an API to query advertising KPIs (CAC and ROAS) using data fetched via an n8n webhook and stored in DuckDB. It uses FastAPI as the web framework and allows comparison of metrics between date ranges.

---

## 📁 Project Structure

```
ads-kpi-api/
│
├── ads.duckdb                 # DuckDB database file
├── sql/
│   ├── kpi.sql                # SQL query with custom date parameters
│   └── kpi_default.sql        # Default SQL query (last 30 days vs previous 30)
├── ingest_duckdb.py          # Script to ingest data from n8n webhook
├── kpi_insights.py           # Script that visualizes KPI results as a table using matplotlib
└── app.py                    # FastAPI server exposing the /kpi endpoint
```

---

## 📦 Requirements

Create a `requirements.txt` file with the following dependencies:

```txt
duckdb>=0.9.2
pandas>=2.0.3
requests>=2.31.0
matplotlib>=3.8.0
fastapi>=0.110.0
uvicorn[standard]>=0.27.0
```

---

## ⚙️ Installation

### 1. Create a virtual environment (optional)

```bash
python -m venv venv
source venv/bin/activate        # macOS/Linux
venv\Scripts\activate           # Windows
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

---

## 📥 Data Ingestion

Run the script to fetch data from the n8n webhook and store it in DuckDB:

```bash
python ingest_duckdb.py
```

> Make sure the webhook is active and publicly accessible. Example:
> `https://krito180816.app.n8n.cloud/webhook-test/get-ads-data`

---

## 🚀 Start the Server

Run the FastAPI server using Uvicorn:

```bash
uvicorn app:app --reload --port 8000
```

The server will be available at:

```
http://127.0.0.1:8000
```

---

## 📊 KPI Endpoint

### Endpoint URL:

```
http://127.0.0.1:8000/kpi?start=2025-01-01&end=2025-01-06
```

### Description:

- Compares CAC (Cost per Acquisition) and ROAS (Return on Ad Spend)
- Between the selected date range and the previous equivalent period
- If no dates are provided, defaults to last 30 days vs previous 30 days

### Example Response:

```json
{
  "cac_cur": 12.34,
  "cac_prev": 10.87,
  "cac_delta_pct": 0.14,
  "roas_cur": 8.21,
  "roas_prev": 9.02,
  "roas_delta_pct": -0.09
}
```

---

## ✅ Persistence Check

You can rerun the ingestion script to verify that data persists in DuckDB:

```bash
python ingest_duckdb.py
```

Expected output:

```
✅ Persistence Verification:
   total_rows  first_load           last_load
0        1234  2025-08-30T...       2025-08-31T...
```

---




## 🤖 Agent Demo – Natural Language Mapping (Bonus)

**User question (natural language):**  
> “Compare CAC and ROAS for last 30 days vs prior 30 days.”

### 🔁 Manual Mapping

- **CAC** is calculated as: `spend / conversions`  
- **ROAS** is calculated as: `conversions * 100 / spend`  
- **Current period**: last 30 days → from `MAX(date) - 29` to `MAX(date)`  
- **Previous period**: prior 30 days → from `MAX(date) - 59` to `MAX(date) - 30`

These calculations are implemented in the SQL file [`sql/kpi_default.sql`](sql/kpi_default.sql), which compares both periods and computes percentage deltas.

### 📦 API Response Example

```json
{
  "cac_cur": 12.34,
  "cac_prev": 10.87,
  "cac_delta_pct": 0.14,
  "roas_cur": 8.21,
  "roas_prev": 9.02,
  "roas_delta_pct": -0.09
}


