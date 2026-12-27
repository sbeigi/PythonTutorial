# درس ۴: فایل را بخوان و خطاها را درست تشخیص بده

در این تمرین قرار است سه موقعیت را جدا کنی: فایل در دسترس نیست، قالب فایل اشتباه است، یا فقط یکی از ردیف‌ها دادهٔ بد دارد. هرکدام تصمیم متفاوتی می‌خواهد.

## مسیر، باز کردن فایل و بستن خودکار

```python
import csv
from pathlib import Path
from tempfile import TemporaryDirectory

with TemporaryDirectory() as folder:
    source = Path(folder) / "contacts.csv"
    source.write_text('name,city\n"Sara, PhD",Tehran\nAli\nAva,Shiraz,extra\n', encoding="utf-8")
    with source.open(encoding="utf-8", newline="") as stream:
        reader = csv.DictReader(stream)
        print(reader.fieldnames)
        for row in reader:
            print(row)
    print(stream.closed)
```

```text
['name', 'city']
{'name': 'Sara, PhD', 'city': 'Tehran'}
{'name': 'Ali', 'city': None}
{'name': 'Ava', 'city': 'Shiraz', None: ['extra']}
True
```

`from ... import ...` اسم موردنیاز را مستقیم وارد می‌کند؛ برای همین `Path(...)` می‌نویسیم. `Path / "name"` اجزای مسیر را به هم وصل می‌کند. `with ... as stream` فایل را به متغیر `stream` می‌دهد و پس از خروج از بلوک، حتی اگر خطا رخ بدهد، آن را می‌بندد؛ شبیه `using` در C#. پوشهٔ موقت مثال هم خودش پاک می‌شود. `encoding="utf-8"` نحوهٔ تبدیل بایت و متن را مشخص می‌کند و `newline=""` باعث می‌شود مدیریت پایان خط به ماژول CSV سپرده شود.

`DictReader` سرستون را در `fieldnames` می‌گذارد و هر ردیف داده را به یک دیکشنری تبدیل می‌کند. ویرگولِ داخل نقل‌قول بخشی از فیلد است. در نمونه، ستون کم با مقدار `None` و ستون اضافه با کلید `None` دیده می‌شود. اگر فایل خالی باشد، `fieldnames` برابر `None` است.

## کدام خطا را باید بگیری؟

```python
for raw in ["12", "abc"]:
    try:
        number = int(raw)
    except ValueError:
        print(f"Bad number: {raw}")
    else:
        print(f"Parsed: {number}")

try:
    raise ValueError("Unexpected header")
except ValueError as error:
    print(error)
```

```text
Parsed: 12
Bad number: abc
Unexpected header
```

`try` دور کدی قرار می‌گیرد که ممکن است خطا بدهد. `except ValueError` فقط آن نوع خطا را می‌گیرد؛ `else` فقط وقتی اجرا می‌شود که بلوک `try` بدون خطا تمام شود. `raise` برای اعلام خطای خودت است و اجرای عادی را همان‌جا قطع می‌کند. برای خطای تبدیل یک سلول، `try` را کوچک نگه دار تا خطای اعتبارسنجی سرستون اشتباهاً در همان شاخه گرفته نشود. فایل گمشده معمولاً `FileNotFoundError` می‌دهد؛ زیرمجموعهٔ `OSError` است و با خراب بودن یک مقدار فرق دارد.

## JSON برای نمایش و برای فایل

```python
import json
from io import StringIO

data = [{"city": "تهران", "visits": 2}]
print(json.dumps(data, ensure_ascii=False))
buffer = StringIO()
json.dump(data, buffer, ensure_ascii=False)
buffer.seek(0)
print(json.load(buffer)[0]["visits"])
```

```text
[{"city": "تهران", "visits": 2}]
2
```

`dumps` متن JSON می‌دهد؛ `dump` همان متن را روی یک جریانِ قابل نوشتن می‌فرستد. `load` از جریانِ قابل خواندن می‌خواند. اینجا `StringIO` نقش فایل متنی داخل حافظه را دارد؛ `seek(0)` قبل از خواندن به ابتدای آن برمی‌گردد. برای فایل واقعی از `Path.open(...)` استفاده کن. `ensure_ascii=False` متن فارسی را خوانا نگه می‌دارد.

قبل از [چالش](README.md)، مشخص کن کدام بررسی باید حتماً قبل از باز کردن مقصد انجام شود؛ باز کردن فایل با حالت `"w"` محتوای قبلی‌اش را همان لحظه خالی می‌کند.

## فیلد خالی با فیلد جاافتاده فرق دارد

```python
import csv
from io import StringIO

source = StringIO("name,city\nAva,\nAli\n")
for row in csv.DictReader(source):
    city = row["city"]
    print(row["name"], repr(city), city is None)
```

```text
Ava '' False
Ali None True
```

در `Ava,` ویرگول می‌گوید ستون دوم هست ولی متنش خالی است. در سطر `Ali` فیلد دوم اصلاً نرسیده است. `if not city` هر دو را یکسان می‌بیند؛ `is None` فقط مورد دوم را می‌گیرد.
