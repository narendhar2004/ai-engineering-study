raw_logs = """
  2026-12-15 09:01:12 | INFO | Service started on port 8080  
  2026-12-15 09:05:44 | WARNING | High memory usage: 82%

  2026-12-15 09:12:03 | ERROR | Database connection timeout  
  2026-12-15 09:15:19 | INFO | Retrying connection...
  2026-12-15 09:16:00 | ERROR | Failed to reach replica node
"""
count = dict()
error = dict()
for line in raw_logs.splitlines():
    line = line.strip()
    if not line:
        continue

    timestamp, level, message = [part.strip() for part in line.split("|")]
    count[level] = count.get(level, 0)+1
    if level == "ERROR":
        error[timestamp] = message

print(f"""=== Log Summary ===""")
for lvl in ("INFO", "WARNING", "ERROR"):
    print(f"{lvl}: {count.get(lvl, 0)}")

print("=== Error Details ===""")
for err in error.keys():
    print(f"[{err}] {error[err]}")
