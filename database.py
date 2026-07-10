import sqlite3

def init_db():
    conn = sqlite3.connect('metrics.db')
    cursor = conn.cursor()
    # 테이블 생성: id, 시간, CPU%, 메모리% 저장
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS metrics (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
            cpu REAL,
            memory REAL
        )
    ''')
    conn.commit()
    conn.close()

def save_metrics(cpu, memory):
    conn = sqlite3.connect('metrics.db')
    cursor = conn.cursor()
    cursor.execute("INSERT INTO metrics (cpu, memory) VALUES (?, ?)", (cpu, memory))
    conn.commit()
    conn.close()
