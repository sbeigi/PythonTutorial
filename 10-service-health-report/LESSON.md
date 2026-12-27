# درس ۱۰: یک ابزار بساز که بتوانی تکه‌تکه تستش کنی

اول مشخص کن هر بخش چه چیزی تحویل بخش بعدی می‌دهد: CLI مسیر و گزینه‌ها را می‌گیرد، اعتبارسنجی دادهٔ خام را به ورودی قابل‌اعتماد تبدیل می‌کند، بررسی سرویس‌ها وضعیت‌ها را می‌دهد و گزارش آن‌ها را جمع می‌زند. این جداسازی باعث می‌شود برای تست شمارنده‌ها حتی فایل یا event loop هم لازم نداشته باشی.

## JSON معتبر لزوماً دادهٔ معتبر نیست

```python
import json
import math

def valid_delay(value):
    if type(value) is int:
        return value >= 0
    if type(value) is float:
        return math.isfinite(value) and value >= 0
    return False

for value in json.loads('[true, 2, 0.5, -1, "2", 1e999]'):
    print(repr(value), "->", valid_delay(value))
```

```text
True -> False
2 -> True
0.5 -> True
-1 -> False
'2' -> False
inf -> False
```

`json.loads` متن را به اشیای پایتون تبدیل می‌کند. عددِ داخل گیومه رشته می‌ماند، `true` به `True` تبدیل می‌شود و `1e999` از محدودهٔ عدد اعشاری بیرون می‌زند. `bool` در پایتون زیرکلاس `int` است؛ در نتیجه `isinstance(True, int)` درست است. بررسی نوع دقیق در این مثال بولی را کنار می‌گذارد. `math.isfinite` یک float نامتناهی یا `NaN` را رد می‌کند. `and` هم اتصال شرط‌هاست: اگر سمت چپ نادرست باشد، سمت راست بررسی نمی‌شود. خراب بودن ساختار JSON می‌تواند `json.JSONDecodeError` بدهد؛ اگر ساختار سالم بود، باز هم باید شکل داده و معنای فیلدها را بررسی کنی.

## گزارش را از روی نتیجه‌های آماده بساز

```python
import json

def count_grades(grades):
    counts = {"pass": 0, "fail": 0}
    for grade in grades:
        counts[grade] += 1
    return counts

print(json.dumps({"counts": count_grades(["pass", "pass"])}, indent=2))
```

```text
{
  "counts": {
    "pass": 2,
    "fail": 0
  }
}
```

از اول همهٔ وضعیت‌ها را در دیکشنری گذاشتیم؛ برای همین `fail` حتی با شمارش صفر در خروجی دیده می‌شود. `+= 1` مقدار فعلی را می‌خواند و مقدار جدید را در همان کلید می‌نویسد. `indent=2` خواندن JSON را راحت‌تر می‌کند و محتوای داده را تغییر نمی‌دهد.

## یک ورودی برای ترمینال، یک ورودی برای تست

```python
import argparse

def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--copies", type=int, default=1)
    args = parser.parse_args(argv)
    if args.copies < 1:
        return 2
    print(f"Copies: {args.copies}")
    return 0

print("exit:", main(["--copies", "3"]))
print("exit:", main(["--copies", "0"]))
```

```text
Copies: 3
exit: 0
exit: 2
```

`parse_args(None)` آرگومان‌های واقعی خط فرمان را می‌خواند؛ دادن یک لیست، همان parser را با ورودی دلخواه آزمایش می‌کند. در اسکریپت واقعی `raise SystemExit(main())` مقدار برگشتی را به کد خروج فرایند تبدیل می‌کند. دقت کن که عدد `0` از نظر نحوی برای `type=int` معتبر است؛ شرط بعد از parse است که آن را از نظر کاربرد رد می‌کند.

## تست کن ورودی خراب خروجی قبلی را از بین نبرد

این تابع یک فایل تنظیمات می‌خواند و فقط تم را صادر می‌کند. مثال را در `test_export.py` بگذار:

```python
import json

import pytest

def export_theme(source, destination):
    settings = json.loads(source.read_text(encoding="utf-8"))
    theme = settings.get("theme") if isinstance(settings, dict) else None
    if theme not in ("light", "dark"):
        raise ValueError("Invalid theme")
    destination.write_text(json.dumps({"theme": theme}), encoding="utf-8")

def test_valid_input_writes_output(tmp_path):
    source = tmp_path / "settings.json"
    destination = tmp_path / "export.json"
    source.write_text('{"theme": "dark", "font_size": 14}', encoding="utf-8")

    export_theme(source, destination)

    assert json.loads(destination.read_text(encoding="utf-8")) == {"theme": "dark"}

@pytest.mark.parametrize(
    ("original", "expected_error"),
    [("{broken", json.JSONDecodeError), ('{"theme": "invalid"}', ValueError)],
)
def test_invalid_input_preserves_output(tmp_path, original, expected_error):
    source = tmp_path / "settings.json"
    destination = tmp_path / "export.json"
    source.write_text(original, encoding="utf-8")
    previous = b'{"theme": "light"}\n'
    destination.write_bytes(previous)

    with pytest.raises(expected_error):
        export_theme(source, destination)

    assert destination.read_bytes() == previous
```

با `uv run --with pytest python -m pytest -q test_export.py` (زمان نمونه است):

```text
...                                                                      [100%]
3 passed in 0.01s
```

`tmp_path` یک پوشهٔ موقت جدا برای هر بار اجرای تست می‌دهد. `parametrize` تست دوم را دو بار اجرا می‌کند: یک بار JSON اصلاً قابل خواندن نیست، یک بار JSON سالم است ولی داده پذیرفتنی نیست. مقایسهٔ بایت‌ها حتی حذف پایان‌خط را هم می‌گیرد. اگر مقصد را قبل از اعتبارسنجی با حالت `"w"` باز کنی، این تست شکست می‌خورد. در [چالش](README.md) می‌توانی علاوه بر محتوای فایل، کد خروج CLI را هم بررسی کنی.
