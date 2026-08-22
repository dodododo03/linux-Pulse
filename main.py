from fastapi import FastAPI, Form
from fastapi.staticfiles import StaticFiles
from database import init_db, save_metrics
from monitor import get_system_metrics, set_threshold, current_threshold

app = FastAPI()

# 서버 시작 시 DB 초기화
init_db()

# 'static' 폴더를 정적 파일(HTML, CSS, JS) 경로로 등록
app.mount("/static", StaticFiles(directory="static"), name="static")

@app.post("/set-threshold")
def update_threshold(threshold: int = Form(...)):
    """웹에서 임계값을 설정하는 API"""
    set_threshold(threshold)
    return {"message": "Success", "threshold": threshold}

@app.get("/metrics")
def get_metrics():
    """시스템 자원 정보를 수집하고 반환하는 API"""
    data = get_system_metrics()
    save_metrics(data['cpu'], data['memory'])
    return data

# 루트("/")로 접속하면 static 폴더 안에 있는 index.html 파일을 직접 열어주도록 설정
from fastapi.responses import FileResponse

@app.get("/", response_class=FileResponse)
def index():
    return "static/index.html"