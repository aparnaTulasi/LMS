import psycopg2
from psycopg2.extras import RealDictCursor

DB_CONFIG = {
    "host": "lmsdb-instance.canskiyc2gmq.us-east-1.rds.amazonaws.com",
    "database": "lmsdb",
    "user": "postgres",
    "password": "Aparna.7",
    "port": 5432
}

def get_conn():
    conn = psycopg2.connect(**DB_CONFIG)
    cur = conn.cursor(cursor_factory=RealDictCursor)
    return conn, cur
