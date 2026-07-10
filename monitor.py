import psutil
import datetime

# 임계값 전역 변수
current_threshold = 80

def set_threshold(new_value):
    global current_threshold
    current_threshold = new_value
    print(f"임계값이 {current_threshold}%로 변경되었습니다.")

def check_cpu_and_alert(cpu_percent):
    if cpu_percent > current_threshold:
        alert_msg = f"[{datetime.datetime.now()}] ⚠️ 경고: CPU 사용량이 {cpu_percent}%를 초과했습니다! (임계값: {current_threshold}%)"
        print(alert_msg)
        with open("alert.log", "a") as f:
            f.write(alert_msg + "\n")

def get_system_metrics():
    cpu = psutil.cpu_percent(interval=1)
    check_cpu_and_alert(cpu)
    
    return {
        "cpu": cpu,
        "memory": psutil.virtual_memory().percent,
        "disk": psutil.disk_usage('/').percent
    }
