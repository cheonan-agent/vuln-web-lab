# vuln-web-lab
FastAPI 기반 웹 보안 실습용 타겟 웹앱

## 초기 설정
레포지토리 받기
```bash
git clone https://github.com/cheonan-agent/vuln-web-lab.git
```

파이썬 패키지 설정
```bash
uv sync
```
<br>

## DB 만들기
```bash
uv run db.py
```

## 서버 띄우기
```bash
uv run uvicorn main:app --reload
```
