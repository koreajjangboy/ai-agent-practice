import psycopg
from getpass import getpass

with psycopg.connect(
    host="aws-0-ap-southeast-2.pooler.supabase.com",
    port=5432,
    dbname="postgres",
    user="ax2_jb_user.cqiqazyhubcgzqqqiynz",
    password=getpass("DB Password: "),
    sslmode="require",
    connect_timeout=10
) as conn:
    with conn.cursor() as cur:
        cur.execute("SELECT current_user, current_schema()")
        print(cur.fetchone())
        print("DB CONNECTION PASS")
