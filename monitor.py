import psutil
import requests

# 기본 임계값 설정 (80%)
current_threshold = 80

# TODO: https://discord.com/api/webhooks/1540594694407327807/ODr1-rzxJZsN6L-pwmPAPAxWAAfqcfSVTFBm6aW1ZiCqiwNYb-5VcRxJWSoStOQnYbgE 
DISCORD_WEBHOOK_URL = "https://discord.com/api/webhooks/1540594694407327807/ODr1-rzxJZsN6L-pwmPAPAxWAAfqcfSVTFBm6aW1ZiCqiwNYb-5VcRxJWSoStOQnYbgE"

def set_threshold(value: int):
    global current_threshold
    current_threshold = value

def send_discord_alert(cpu_usage: int):
    """디스코드 웹훅으로 경고 메시지를 전송하는 함수"""
    if not DISCORD_WEBHOOK_URL or "여기에" in DISCORD_WEBHOOK_URL:
        print("디스코드 웹훅 URL이 설정되지 않았습니다.")
        return

    message = f" **[LinuxPulse 경고]** CPU 사용량이 임계치를 초과했습니다! 현재 사용량: **{cpu_usage}%** (설정 기준: {current_threshold}%)"
    
    data = {
        "content": message
    }
    
    try:
        response = requests.post(DISCORD_WEBHOOK_URL, json=data)
        response.raise_for_status()
    except Exception as e:
        print(f"디스코드 알림 전송 실패: {e}")

def get_system_metrics():
    """시스템 메트릭을 수집하고, 임계치 초과 시 디스코드 알림을 트리거합니다."""
    cpu = psutil.cpu_percent(interval=1)
    memory = psutil.virtual_memory().percent
    
    # 설정한 임계값을 초과하는지 검사
    if cpu >= current_threshold:
        send_discord_alert(int(cpu))
        
    return {
        "cpu": cpu,
        "memory": memory,
        "threshold": current_threshold
    }