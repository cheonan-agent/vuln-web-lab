import logging

from fastapi import FastAPI, Form, Request
from fastapi.responses import HTMLResponse

from db import get_conn


logging.basicConfig(
    filename="login.log",
    level=logging.INFO,
    format="%(asctime)s %(message)s",
    encoding="utf-8"
)
logger = logging.getLogger("login")


LOGIN_PAGE = """
<h1>로그인</h1>
<form method="post" action="/login">
    <input name="username" placeholder="아이디">
    <input name="password" type="password" placeholder="비밀번호">
    <button>로그인</button>
</form>
"""


app = FastAPI()

@app.get("/login", response_class=HTMLResponse)
def login_page():
    return LOGIN_PAGE


@app.post("/login", response_class=HTMLResponse)
def login(request: Request, username: str = Form(""), password: str = Form("")):
    ip = request.client.host
    logger.info(f"TRY ip={ip} username={username!r}")

    conn = get_conn()
    query = f"SELECT * FROM users WHERE username='{username}' AND password='{password}'"
    print(query)
    user = conn.execute(query).fetchone()
    conn.close()

    if user:
        logger.info(f"SUCCESS ip={ip} username={username!r} login_as={user['username']}")
        return f"<h1>{user['username']}님 환영합니다</h1>"
    logger.info(f"FAIL ip={ip} username={username!r}")
    return HTMLResponse("<h1>로그인 실패</h1>", status_code=401)