from fastapi import FastAPI, Query
import duckdb
import pandas as pd
from typing import Optional
from datetime import datetime, timedelta

app = FastAPI()

@app.get("/kpi")
def get_kpi(end: Optional[str] = Query(None)):
    con = duckdb.connect("ads.duckdb")

    if end:
        # Calcular fechas
        end_date = datetime.strptime(end, "%Y-%m-%d").date()
        start_date = end_date - timedelta(days=29)
        prev_end_date = start_date - timedelta(days=1)
        prev_start_date = prev_end_date - timedelta(days=29)

        with open("sql/kpi.sql", "r") as f:
            query = f.read()

        df = con.execute(query, [
            str(start_date), str(end_date),
            str(prev_start_date), str(prev_end_date)
        ]).fetchdf()
    else:
        # Usar SQL sin parámetros
        with open("sql/kpi_default.sql", "r") as f:
            query = f.read()

        df = con.execute(query).fetchdf()

    df.fillna(0, inplace=True)
    df = df.round(2)
    return df.to_dict(orient="records")[0]
