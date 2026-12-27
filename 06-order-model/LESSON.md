# درس ۶: کلاس برای رفتار، dataclass برای داده

اگر از C# می‌آیی، `dataclass` برای مدل‌هایی که چند فیلد و کمی رفتار دارند حس آشنایی دارد. ابتدا ببین یک کلاس معمولی چطور وضعیت نگه می‌دارد، بعد ببین `dataclass` کدام کارهای تکراری را از دوشت برمی‌دارد.

## self و ساخت نمونه

```python
class Counter:
    def __init__(self, start):
        self.value = start

    def increment(self):
        self.value += 1
        return self.value

first = Counter(10)
second = Counter(0)
print(first.increment())
print(second.value)
```

```text
11
0
```

`class` کلاس را تعریف می‌کند. بعد از ساخت نمونه، `__init__` فیلدهای آن را مقداردهی می‌کند. `self` مثل `this` به نمونهٔ جاری اشاره دارد، با این فرق که در امضای متد صریح می‌آید. هنگام نوشتن `first.increment()` پایتون خودش `first` را به‌عنوان `self` می‌فرستد. `start` پارامتر محلی است؛ `self.value` روی نمونه می‌ماند.

## decorator، اعتبارسنجی و مقایسه

```python
from dataclasses import dataclass

@dataclass(frozen=True)
class Note:
    text: str

    def __post_init__(self):
        if not self.text.strip():
            raise ValueError("Empty note")

first = Note("Read")
second = Note("Read")
print(first)
print(first == second)
print(first is second)

try:
    Note("   ")
except ValueError as error:
    print(error)
```

```text
Note(text='Read')
True
False
Empty note
```

`@dataclass` یک decorator است: بعد از تعریف کلاس روی آن اعمال می‌شود و به‌طور پیش‌فرض از روی فیلدها `__init__`، نمایش متنی و مقایسهٔ مقداری می‌سازد. `==` در این مثال مقادیر فیلدهای دو نمونه از یک کلاس را مقایسه می‌کند؛ `is` می‌پرسد آیا هر دو متغیر به همان شیء اشاره می‌کنند. `__post_init__` بعد از مقداردهی فیلدها اجرا می‌شود و جای خوبی برای بررسی ورودی است. `frozen=True` جلوی انتساب عادی به فیلدها را می‌گیرد؛ اگر فیلدی لیست باشد، اعضای آن هنوز قابل تغییرند.

## هر نمونه باید لیست خودش را داشته باشد

```python
from dataclasses import dataclass, field

@dataclass
class Notebook:
    notes: list[str] = field(default_factory=list)

first = Notebook()
second = Notebook()
first.notes.append("Read")
print(first.notes)
print(second.notes)
```

```text
['Read']
[]
```

به `default_factory` خود تابع `list` را می‌دهی. هر بار که بدون `notes` نمونه می‌سازی، آن تابع صدا زده می‌شود و یک لیست تازه می‌دهد. اگر خودت یک لیست بدهی، dataclass آن را کپی نمی‌کند. در مدل واقعی، می‌توانی به‌جای رشته، یک شیء از کلاس دیگری داخل لیست داشته باشی؛ این همان ترکیب اشیاست. برای جمع زدن مقادیر هم `sum` مفید است و روی ورودی خالی پیش‌فرض `0` می‌دهد.

در [چالش](README.md) حالتی را در نظر بگیر که یک کالا در دو سطر آمده و سفارش تنها در مجموع از موجودی بیشتر می‌شود. قبل از تغییر وضعیت انبار باید بتوانی تصمیم بگیری کل سفارش پذیرفته می‌شود یا نه.

## مدل مرکب: سفر چند بخش دارد

```python
from dataclasses import dataclass, field

@dataclass(frozen=True)
class Leg:
    minutes: int

@dataclass
class Trip:
    legs: list[Leg] = field(default_factory=list)

    def duration(self):
        return sum(leg.minutes for leg in self.legs)

print(Trip().duration())
print(Trip([Leg(15), Leg(25)]).duration())
```

```text
0
40
```

سفر چند بخش دارد؛ خودش نوعی بخش نیست. به همین دلیل `Trip` یک لیست از `Leg`ها دارد. عبارت `leg.minutes for leg in self.legs` دقیقهٔ هر بخش را یکی‌یکی به `sum` می‌دهد. جمع ورودی خالی هم `0` است.
