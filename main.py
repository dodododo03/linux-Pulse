from fastapi import FastAPI, Form
from fastapi.responses import HTMLResponse
from database import init_db, save_metrics
from monitor import get_system_metrics, set_threshold, current_threshold

app = FastAPI()

# 서버 시작 시 DB 초기화
init_db()

@app.post("/set-threshold")
def update_threshold(threshold: int = Form(...)):
    """웹에서 임계값을 설정하는 API"""
    set_threshold(threshold)
    return {"message": "Success", "threshold": threshold}

@app.get("/metrics")
def get_metrics():
    data = get_system_metrics()
    save_metrics(data['cpu'], data['memory'])
    return data
    """시스템 자원 정보를 수집하고 반환하는 API"""
   

@app.get("/", response_class=HTMLResponse)
def index():
    """실시간 대시보드 UI (Chart.js 포함)"""
    return """
    <html>
        <head>
            <title>LinuxPulse</title>
            <script src="https://cdn.jsdelivr.net/npm/chart.js"></script>
            <style>body { background: #121212; color: white; font-family: sans-serif; display: flex; flex-direction: column; align-items: center; }</style>
        </head>
        <body>
            <h1>LinuxPulse Real-time</h1>
            <div>
                <input type="number" id="thresholdInput" value="80">
                <button onclick="updateThreshold()">임계값 변경</button>
            </div>
            <div style="width: 80%;"><canvas id="myChart"></canvas></div>
            <script>
                const ctx = document.getElementById('myChart').getContext('2d');
                const chart = new Chart(ctx, {
                    type: 'line',
                    data: { labels: [], datasets: [{ label: 'CPU Usage (%)', data: [], borderColor: '#00ff00', fill: false }] },
                    options: { responsive: true, scales: { y: { min: 0, max: 100 } } }
                });

                async function update() {
                    const res = await fetch('/metrics');
                    const data = await res.json();
                    const now = new Date().toLocaleTimeString();
                    
                    chart.data.labels.push(now);
                    chart.data.datasets[0].data.push(data.cpu);
                    if (chart.data.labels.length > 10) { chart.data.labels.shift(); chart.data.datasets[0].data.shift(); }
                    chart.update();
                }

                async function updateThreshold() {
                    const val = document.getElementById('thresholdInput').value;
                    const formData = new FormData();
                    formData.append('threshold', val);
                    await fetch('/set-threshold', { method: 'POST', body: formData });
                    alert('임계값이 ' + val + '%로 설정되었습니다!');
                }

                setInterval(update, 2000);
            </script>
        </body>
    </html>
    """

