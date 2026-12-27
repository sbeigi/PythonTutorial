# درس ۷: تا نتیجهٔ بعدی بخوان، نه تا انتهای ورودی

گاهی فقط دو نتیجهٔ اول را لازم داری. اگر اول کل فایل را به لیست تبدیل کنی، هزینهٔ خواندن همهٔ ردیف‌ها را داده‌ای. iterator اجازه می‌دهد هر بار فقط عضو بعدی را بخواهی.

## iterable، iterator و مصرف شدن

```python
words = ["tea", "coffee"]
cursor = iter(words)
print(next(cursor))
print(list(cursor))
print(next(cursor, "<end>"))
print(list(words))
```

```text
tea
['coffee']
<end>
['tea', 'coffee']
```

لیست یک iterable است: می‌توانی با `iter(words)` از آن iterator بگیری. iterator موقعیت فعلی را نگه می‌دارد؛ `next` عضو بعدی را می‌گیرد و جلو می‌رود. بدون مقدار پیش‌فرض، وقتی چیزی نمانده `StopIteration` رخ می‌دهد. `for` خودش iterator می‌گیرد و با رسیدن به پایان متوقف می‌شود. پیمایش iterator لیست اصلی را تغییر نمی‌دهد، ولی خود iterator به عقب برنمی‌گردد.

## yield دقیقاً کجا اجرا را متوقف می‌کند؟

```python
from itertools import islice

def readings():
    print("Read 1")
    yield 10
    print("Read 2")
    yield 20
    print("Read 3")
    yield 30

stream = readings()
print("Ready")
print(list(islice(stream, 2)))
print("Resume")
print(next(stream))
```

```text
Ready
Read 1
Read 2
[10, 20]
Resume
Read 3
30
```

تابعی که `yield` دارد موقع فراخوانی یک generator می‌دهد و بدنه‌اش هنوز اجرا نمی‌شود؛ به همین دلیل `Ready` اول چاپ شد. `yield` یک مقدار می‌دهد و اجرای تابع را همان‌جا نگه می‌دارد. درخواست بعدی از دستور پس از `yield` ادامه پیدا می‌کند، شبیه `yield return` در C#. `return` یا رسیدن به انتهای تابع، generator را تمام می‌کند. `islice(stream, 2)` خودش هم تنبل است؛ `list` در این مثال فقط همان دو عضو را از آن می‌خواهد، پس `Read 3` هنوز چاپ نشده است.

## شمارهٔ سطر با رد کردن سطر عوض نمی‌شود

```python
lines = ["apple", "", "pear"]
for number, line in enumerate(lines, start=1):
    if not line:
        continue
    print(f"{number}: {line}")
```

```text
1: apple
3: pear
```

`enumerate` کنار هر عضو، شماره‌اش را هم می‌دهد. چون شماره قبل از شرط تعیین شده، خط خالی خروجی ندارد ولی شمارهٔ خودش را مصرف می‌کند. فایل باز هم iterable است؛ در [چالش](README.md) ساخت generator و مصرف نتیجه‌اش را در محدودهٔ `with` نگه دار تا موقع خواندن، فایل بسته نشده باشد. برای آزمایش تنبلی، بعد از چند مقدار در ورودی یک `raise AssertionError(...)` بگذار؛ اگر مصرف‌کننده بیش از حد جلو برود، همان‌جا معلوم می‌شود.

## اگر یک عضو بیشتر بخوانی چه می‌شود؟

```python
from itertools import islice

def readings():
    yield "cold"
    yield "warm"
    raise AssertionError("Read too far")

stream = readings()
print(list(islice(stream, 2)))
try:
    next(stream)
except AssertionError as error:
    print(error)
```

```text
['cold', 'warm']
Read too far
```

خط دوم فقط به‌خاطر `next` صریح چاپ می‌شود. `islice` بعد از دو عضو توقف کرده است. اگر مستقیم `list(stream)` را روی generator تازه اجرا کنی، جمع‌کردن لیست به خطا می‌رسد. با این آزمایش لازم نیست فایل بزرگ یا زمان‌سنج داشته باشی.
