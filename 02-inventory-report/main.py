def build_report(rows, threshold=3):
    warehouses = []
    counts ={}
    for warehouse, kala, tedad in rows:
        warehouses.append(warehouse)
        if tedad < 3:
            counts[kala] = counts.get(kala,0) + tedad
    return {"warehouses":{number for number in warehouses}, "low_stock":counts}


rows = [("West", "B", 1), ("East", "A", 1), ("West", "A", 1),
        ("East", "C", 3), ("East", "D", 1)]

print(build_report(rows))