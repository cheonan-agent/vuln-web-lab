import sqlite3

DB = "data/lab.db"

def get_conn():
    conn = sqlite3.connect(DB)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_conn()
    conn.execute("DROP TABLE IF EXISTS users")
    conn.execute(
        "CREATE TABLE users (id INTEGER PRIMARY KEY, username TEXT, password TEXT)"
    )
    conn.executemany(
        "INSERT INTO users (username, password) VALUES (?, ?)",
        [("admin", "admin-pw-1234"), ("user1", "user1-pm")],
    )
    conn.commit()
    conn.close()


if __name__ == "__main__":
    init_db()
    print("DB 생성 완료")