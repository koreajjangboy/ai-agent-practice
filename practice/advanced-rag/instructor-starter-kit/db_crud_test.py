import psycopg
from getpass import getpass

with psycopg.connect(
    host="aws-0-ap-southeast-2.pooler.supabase.com",
    port=5432,
    dbname="postgres",

    # [변경 1] 본인의 DB 계정명으로 변경 (프로젝트 ID 유지)
    user="ax2_jb_user.cqiqazyhubcgzqqqiynz",

    # 비밀번호는 실행 시 직접 입력
    password=getpass("DB Password: "),
    sslmode="require",
    connect_timeout=10
) as conn:
    with conn.cursor() as cur:

        # 개인 DB 계정 및 Schema 확인
        cur.execute("SELECT current_user, current_schema()")

        assert cur.fetchone() == (
            # [변경 2] 본인의 DB 계정명으로 변경
            "ax2_jb_user",

            # [변경 3] 본인의 Schema 이름으로 변경
            "ax2_jb"
        ), "Account or schema mismatch"

        print("DB CONNECTION PASS")

        # 테스트 테이블 생성
        cur.execute("""
            -- [변경 4] 본인의 Schema 이름으로 변경
            CREATE TABLE IF NOT EXISTS ax2_jb.crud_test (
                id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
                content TEXT NOT NULL,
                created_at TIMESTAMPTZ DEFAULT NOW()
            )
        """)

        print("TABLE CREATE PASS")

        # CREATE: 테스트 데이터 등록
        cur.execute("""
            -- [변경 5] 본인의 Schema 이름으로 변경
            INSERT INTO ax2_jb.crud_test (content)
            VALUES (%s)
            RETURNING id
        """, ("Advanced RAG CRUD Test",))

        created_id = cur.fetchone()[0]

        print(f"CREATE PASS: id={created_id}")

        # READ: 등록한 데이터 조회
        cur.execute("""
            -- [변경 6] 본인의 Schema 이름으로 변경
            SELECT id, content, created_at
            FROM ax2_jb.crud_test
            WHERE id = %s
        """, (created_id,))

        row = cur.fetchone()

        # 조회 결과 검증
        assert row is not None, "Data not found"
        assert row[1] == "Advanced RAG CRUD Test"

        print(f"READ PASS: {row}")

    # 데이터베이스 변경사항 저장
    conn.commit()

    print("COMMIT PASS")
