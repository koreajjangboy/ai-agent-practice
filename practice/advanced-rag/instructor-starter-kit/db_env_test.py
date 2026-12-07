import psycopg
from dotenv import dotenv_values

# .env 파일에서 DB 접속 정보 가져오기
config = dotenv_values(".env")

with psycopg.connect(
    host=config["DB_HOST"],
    port=int(config["DB_PORT"]),
    dbname=config["DB_NAME"],
    user=config["DB_USER"],
    password=config["DB_PASSWORD"],
    sslmode=config["DB_SSLMODE"],
    connect_timeout=10,
) as conn:
    with conn.cursor() as cur:
        cur.execute("""
            SELECT current_user, current_schema()
        """)
        db_user, db_schema = cur.fetchone()

        # 개인 DB 계정 및 Schema 일치 여부 확인
        expected_user = config["DB_USER"].split(".")[0]

        assert db_user == expected_user, f"Account mismatch: {db_user} != {expected_user}"
        assert db_schema == config["DB_SCHEMA"], f"Schema mismatch: {db_schema} != {config['DB_SCHEMA']}"

        print(f"DB USER: {db_user}")
        print(f"DB SCHEMA: {db_schema}")
        print("ENV DB CONNECTION PASS")
