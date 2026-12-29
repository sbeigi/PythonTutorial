def valid_logs(lines):
    messages = []
    for line in lines:
        if "error" in line.lower() or "info" in line.lower() or "warn" in line.lower():
            messages.append(line.strip())
    return messages

def summarize_logs(lines):
    summery = {}
    for line in lines:
        splited = line.split(maxsplit=1)

        if(len(splited)) != 2:
            continue

        if(splited[0].lower() not in ("info","warn","error")):
            continue

        summery[splited[0].upper()] = summery.get(splited[0].upper(),0)+1
            
    return summery

sample = ["INFO App started", " error   Timeout ", "INFO Retry",
         "", "WARN", "DEBUG Trace", "warn Pool is full"]

print(summarize_logs(sample))