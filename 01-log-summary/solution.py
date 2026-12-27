def summarize_logs(lines):
    valid_levels = {"INFO", "WARN", "ERROR"}
    counts = {}

    for line in lines:
        parts = line.split(maxsplit=1)
        if len(parts) != 2 or not parts[1].strip():
            continue

        level = parts[0].upper()
        if level in valid_levels:
            counts[level] = counts.get(level, 0) + 1

    return counts


if __name__ == "__main__":
    lines = ["INFO App started", " error   Timeout ", "INFO Retry",
             "", "WARN", "DEBUG Trace", "warn Pool is full"]
    print(summarize_logs(lines))
