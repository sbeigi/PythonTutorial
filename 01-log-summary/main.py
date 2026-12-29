def valid_logs(lines):
    messages = []
    for line in lines:
        if "error" in line.lower() or "info" in line.lower() or "warn" in line.lower():
            messages.append(line.strip())
    return messages

def summarize_logs(lines):
    summery = {"INFO": 0, "ERROR": 0, "WARN": 0}
    for line in lines:
        if "error" in line.lower():
            summery["ERROR"] = summery["ERROR"]+1
        elif "info" in line.lower():
            summery["INFO"] = summery["INFO"]+1
        elif "warn" in line.lower():
            summery["WARN"] = summery["WARN"]+1
            
    return summery

sample = ["INFO App started", " error   Timeout ", "INFO Retry",
         "", "WARN", "DEBUG Trace", "warn Pool is full"]

print(summarize_logs(sample))