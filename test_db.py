from sqlalchemy import create_engine, text
from urllib.parse import quote_plus

params = quote_plus(
    "DRIVER={ODBC Driver 17 for SQL Server};"
    "SERVER=DESKTOP-F6N31KN\\SQLEXPRESS;"
    "DATABASE=FastAPI;"
    "Trusted_Connection=yes;"
)

engine = create_engine(
    f"mssql+pyodbc:///?odbc_connect={params}"
)

with engine.connect() as conn:
    result = conn.execute(text("SELECT * FROM Products"))

    for row in result:
        print(row)

print("the end")