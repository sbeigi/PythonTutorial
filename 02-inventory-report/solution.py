def build_report(rows, threshold=3):
    warehouses = {warehouse for warehouse, _, _ in rows}
    totals = {}

    for _, sku, quantity in rows:
        totals[sku] = totals.get(sku, 0) + quantity

    low_stock = [(sku, total) for sku, total in totals.items() if total < threshold]
    return {
        "warehouses": sorted(warehouses),
        "low_stock": sorted(low_stock, key=lambda item: (item[1], item[0])),
    }


if __name__ == "__main__":
    rows = [("West", "B", 1), ("East", "A", 1), ("West", "A", 1),
            ("East", "C", 3), ("East", "D", 1)]
    print(build_report(rows))
