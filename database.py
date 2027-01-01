import os
import oracledb

def get_connection():
    return oracledb.connect(
        user=os.getenv("DB_USER", "cyber_portfolio"),
        password=os.environ["DB_PASSWORD"],
        dsn=os.getenv("DB_DSN", "localhost:1521/XEPDB1")
    )