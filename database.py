from sqlalchemy.orm import sessionmaker
from sqlalchemy import create_engine, text
from urllib.parse import quote_plus

params = quote_plus(
    "DRIVER={ODBC Driver 17 for SQL Server};"
    "SERVER=DESKTOP-F6N31KN\\SQLEXPRESS;"
    "DATABASE=FastAPI;"
    "Trusted_Connection=yes;"
)

DATABASE_URL = f"mssql+pyodbc:///?odbc_connect={params}"

engine = create_engine(
    f"mssql+pyodbc:///?odbc_connect={params}"
)

session = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)