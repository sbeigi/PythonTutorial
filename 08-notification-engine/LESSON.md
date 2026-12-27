# درس ۸: به رفتار وابسته باش، نه به کلاس مشخص

در C# برای قابل‌تعویض بودن دو پیاده‌سازی معمولاً یک interface تعریف می‌کنی. در پایتون هم می‌شود قرارداد نوشت، ولی لازم نیست هر کلاس صریحاً اعلام کند که آن قرارداد را پیاده کرده است.

## Type hint چه کاری می‌کند؟

```python
def label(value: str | None) -> str:
    if value is None:
        return "(missing)"
    return f"Value: {value}"

print(label(None))
print(label("ready"))
print(label(42))
```

```text
(missing)
Value: ready
Value: 42
```

`value: str | None` نوع‌های مورد انتظار ورودی را می‌گوید و `-> str` نوع خروجی را. فراخوانی سوم خلاف قرارداد است و ابزار بررسی نوع می‌تواند به آن ایراد بگیرد. خود پایتون جلویش را نمی‌گیرد؛ f-string می‌تواند عدد را هم به متن تبدیل کند. برای اعتبارسنجی زمان اجرا باید خودت شرط بنویسی یا از ابزار اعتبارسنجی استفاده کنی. اگر ورودی را فقط پیمایش می‌کنی، `Iterable[str]` از `collections.abc` انتخاب عمومی‌تری از `list[str]` است؛ تاپل و generator را هم پوشش می‌دهد.

## Protocol و duck typing

```python
from typing import Protocol

class Formatter(Protocol):
    def format(self, value: str) -> str: ...

class UpperFormatter:
    def format(self, value: str) -> str:
        return value.upper()

def render(formatter: Formatter, value: str) -> str:
    return formatter.format(value)

print(render(UpperFormatter(), "hello"))
```

```text
HELLO
```

`Formatter` اسم متد و امضای مورد انتظار را مشخص می‌کند. `...` اینجا یعنی بدنهٔ قابل استفاده‌ای برای متد تعریف نکرده‌ایم؛ رفتار را پیاده‌سازی واقعی می‌دهد. `UpperFormatter` از `Formatter` ارث نبرده، اما متدی با امضای مناسب دارد؛ ابزار بررسی نوع می‌تواند آن را بپذیرد. در زمان اجرا، `render` فقط متد را صدا می‌زند. به این سبک می‌گویند duck typing: تا وقتی شیء رفتار لازم را دارد، کلاسش اهمیتی ندارد. اگر متد اصلاً وجود نداشته باشد، همان فراخوانی `AttributeError` می‌دهد.

## تست کن خطا قبل از تغییر وضعیت رخ دهد

این مثال را در `test_archiving.py` بگذار:

```python
import pytest

class ArchiveSpy:
    def __init__(self):
        self.calls = []

    def archive(self, record_id):
        self.calls.append(record_id)

def archive_record(store, record_id):
    if record_id <= 0:
        raise ValueError("Invalid record id")
    store.archive(record_id)

def test_valid_record_is_archived():
    store = ArchiveSpy()
    archive_record(store, 12)
    assert store.calls == [12]

def test_invalid_record_does_not_touch_store():
    store = ArchiveSpy()
    with pytest.raises(ValueError, match="Invalid record id"):
        archive_record(store, 0)
    assert store.calls == []
```

با `uv run --with pytest python -m pytest -q test_archiving.py` (زمان نمونه است):

```text
..                                                                       [100%]
2 passed in 0.01s
```

`pytest.raises` نوع خطا را بررسی می‌کند و `match` اینجا بخشی از پیام را هم می‌سنجد. `assert` بعد از بلوک یک سؤال جدا می‌پرسد: آیا تا قبل از خطا تماسی ثبت شده؟ اگر `store.archive(...)` را بالاتر از اعتبارسنجی ببری، هنوز `ValueError` می‌گیری، ولی فهرست به‌جای `[]` برابر `[0]` می‌شود و تست شکست می‌خورد.

در [چالش](README.md) همین ایده را برای بررسی ترتیب ارسال و اطمینان از اینکه ورودی نامعتبر ارسالی ایجاد نمی‌کند به کار ببر.
