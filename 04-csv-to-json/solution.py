import csv
import json
from pathlib import Path
from tempfile import TemporaryDirectory


def convert_csv(source, destination):
    records = []
    rejected = 0

    with Path(source).open(encoding="utf-8", newline="") as stream:
        reader = csv.DictReader(stream)
        if reader.fieldnames != ["name", "quantity"]:
            raise ValueError("Expected CSV header: name,quantity")

        for row in reader:
            if None in row or row["name"] is None or row["quantity"] is None:
                rejected += 1
                continue

            name = row["name"].strip()
            try:
                quantity = int(row["quantity"])
            except ValueError:
                rejected += 1
                continue

            if not name or quantity < 0:
                rejected += 1
                continue

            records.append({"name": name, "quantity": quantity})

    with Path(destination).open("w", encoding="utf-8") as stream:
        json.dump(records, stream, ensure_ascii=False, indent=2)

    return rejected


def main():
    with TemporaryDirectory() as folder:
        source = Path(folder) / "items.csv"
        destination = Path(folder) / "items.json"
        source.write_text(
            'name,quantity\nمداد,4\n"Pen, blue",2\nBroken,-1\n,3\nBook,x\n',
            encoding="utf-8",
        )
        rejected = convert_csv(source, destination)
        print(destination.read_text(encoding="utf-8"))
        print(f"Rejected: {rejected}")


if __name__ == "__main__":
    main()
