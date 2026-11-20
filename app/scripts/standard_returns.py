import sqlite3

import pandas as pd
from sqlalchemy import create_engine, text

from app.db_storage.config import settings

engine = create_engine("sqlite:///data/historical_stock_data.db")
db_path = settings.DATABASE_URL
conn = sqlite3.connect(db_path)

symbol = input("Provide a ticker: ")
query_ohlc_old = (
    "SELECT ticker, date, open, high, low, close FROM stock_data WHERE ticker = ?"
)
query_ohlc = text(
    "SELECT ticker, date, open, close FROM stock_data WHERE ticker = :symbol"
)

return_periods = {
    "ret_week": 5,
    "ret_month": 21,
    "ret_3months": 63,
    "ret_6months": 126,
    "ret_12months": 252,
}

print(type(query_ohlc))
# df = pd.read_sql_query(query_ohlc, conn, params=(symbol,))
with engine.connect() as conn:
    df = pd.read_sql(query_ohlc, conn, params={"symbol": "MRNA"})
# df = pd.read_sql_query(query_ohlc, conn)

df["date"] = pd.to_datetime(df["date"])
df = df.sort_values(["ticker", "date"]).reset_index(drop=True)

grouped_close = df.groupby("ticker")["close"]

for col_name, days in return_periods.items():
    df[col_name] = grouped_close.pct_change(periods=days)

latest_date = df["date"].max()
latest_momentum = df[df["date"] == latest_date].sort_values(
    "ret_3months", ascending=False
)
latest_momentum[
    ["ticker", "close", "ret_week", "ret_month", "ret_3months", "ret_6months"]
].head(15)
print(latest_momentum)
