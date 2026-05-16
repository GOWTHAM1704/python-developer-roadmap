import re

# Sample log data
log_data = """
127.0.0.1 - - [16/May/2026:10:30:01 +0530] "GET /home HTTP/1.1" 200 1024
192.168.1.1 - - [16/May/2026:10:30:05 +0530] "POST /login HTTP/1.1" 401 256
127.0.0.1 - - [16/May/2026:10:30:10 +0530] "GET /dashboard HTTP/1.1" 200 5012
10.0.0.5 - - [16/May/2026:10:30:15 +0530] "GET /admin HTTP/1.1" 403 128
"""

def parse_logs(data):
    # Regex to capture IP, Timestamp, Method, Path, and Status Code
    pattern = r'(\d+\.\d+\.\d+\.\d+) - - \[(.*?)\] "(GET|POST|PUT|DELETE) (.*?) HTTP/1.1" (\d+) \d+'
    
    matches = re.findall(pattern, data)
    
    print("--- 🔍 Log Analysis Report ---")
    for ip, time, method, path, status in matches:
        status_label = "✅ SUCCESS" if status == "200" else "❌ ERROR"
        print(f"[{time}] {ip} - {method} {path} -> {status} ({status_label})")

if __name__ == "__main__":
    parse_logs(log_data)
