import psutil
import sqlite3
from datetime import datetime

conn = sqlite3.connect("system.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS system_stats (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    timestamp TEXT,
    cpu REAL,
    memory REAL
)
""")

cpu_usage = psutil.cpu_percent()
memory_usage = psutil.virtual_memory().percent
timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

cursor.execute("""
INSERT INTO system_stats (timestamp, cpu, memory)
VALUES (?, ?, ?)
""", (timestamp, cpu_usage, memory_usage))

conn.commit()

log = f"[{timestamp}] CPU: {cpu_usage}% | Memory: {memory_usage}%\n"

with open("logs.txt", "a") as file:
    file.write(log)

print(log)

conn.close()