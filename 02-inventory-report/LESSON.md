# درس ۲: داده را گروه‌بندی کن، بعد مرتبش کن

وقتی از یک ورودی چند نوع خروجی می‌خواهی، ساختار داده را بر اساس کاری که قرار است انجام دهد انتخاب کن: تاپل برای یک ردیف، مجموعه برای حذف تکرار، دیکشنری برای نگاشت کلید به مقدار و لیست برای نتیجه‌ای که ترتیب دارد.

## تاپل و باز کردن اعضایش

```python
measurements = [("Shiraz", 19), ("Yazd", 18)]
for city, temperature in measurements:
    print(f"{city}: {temperature}")
print(measurements[0][1])
```

```text
Shiraz: 19
Yazd: 18
19
```

در هر دور حلقه، پایتون دو عضو تاپل را در `city` و `temperature` می‌گذارد؛ شبیه deconstruction در C#. تعداد متغیرها باید با تعداد اعضا یکی باشد. تاپل اجازه نمی‌دهد عضو اولش را عوض کنی، اما اگر یکی از اعضا یک لیست باشد، خود آن لیست همچنان قابل تغییر است.

## مجموعه، comprehension و زوج‌های دیکشنری

```python
numbers = [3, 1, 3, 2]
unique = {number for number in numbers}
doubled = [number * 2 for number in numbers if number > 1]
print(sorted(unique))
print(doubled)

ratings = {"pen": 4, "book": 2}
print(list(ratings.items()))
```

```text
[1, 2, 3]
[6, 6, 4]
[('pen', 4), ('book', 2)]
```

عبارت دوم را این‌طور بخوان: «برای هر `number` در `numbers`، اگر از ۱ بزرگ‌تر بود، دو برابرش را داخل لیست بگذار.» شبیه `Where(...).Select(...).ToList()` است و همان موقع لیست را می‌سازد. آکولاد بدون `:` در این نوع عبارت مجموعه می‌سازد؛ مجموعه عضو تکراری ندارد و نباید برای ترتیب خروجی به آن تکیه کرد. برای مجموعهٔ خالی `set()` بنویس؛ `{}` دیکشنری خالی است. `items()` زوج‌های کلید و مقدار را می‌دهد و داخل حلقه می‌توانی آن‌ها را به شکل `for key, value in ratings.items()` باز کنی.

## مرتب‌سازی با دو معیار، بدون تغییر ورودی

```python
cities = [("Qom", 21), ("Yazd", 18), ("Bam", 18)]
ordered = sorted(cities, key=lambda item: (item[1], item[0]))
print(ordered)
print(cities)

alias = cities
snapshot = cities.copy()
alias.append(("Rasht", 17))
print(len(cities), len(snapshot))
```

```text
[('Bam', 18), ('Yazd', 18), ('Qom', 21)]
[('Qom', 21), ('Yazd', 18), ('Bam', 18)]
4 3
```

`lambda item: ...` یک تابع کوچک با یک عبارت است؛ اینجا فقط می‌گوید هر عضو را با چه کلیدی مقایسه کنیم. چون کلید یک تاپل است، ابتدا دما و در صورت تساوی نام مقایسه می‌شود؛ نقش `OrderBy` و `ThenBy` را با هم دارد. `sorted` لیست جدید می‌دهد. `list.sort()` همان لیست را تغییر می‌دهد و `None` برمی‌گرداند. انتساب `alias = cities` هیچ کپی‌ای نمی‌سازد. `copy()` هم فقط ظرف بیرونی را کپی می‌کند؛ اگر اعضا لیست یا دیکشنری باشند، هر دو ظرف هنوز به همان اعضا اشاره دارند.

در [چالش](README.md) یک بار ورودی را قبل و بعد از فراخوانی چاپ کن. حالا می‌دانی چه رفتاری نشان می‌دهد مرتب‌سازی را در جای درستی انجام داده‌ای.

## کپی سطحی روی دادهٔ تودرتو

```python
groups = [["pen"], ["book"]]
snapshot = groups.copy()
groups[0].append("ink")
groups.append(["paper"])
print(groups)
print(snapshot)
print(groups is snapshot, groups[0] is snapshot[0])
```

```text
[['pen', 'ink'], ['book'], ['paper']]
[['pen', 'ink'], ['book']]
False True
```

`paper` فقط به ظرف بیرونیِ اصلی اضافه شد. `ink` داخل لیستی اضافه شد که هر دو به آن اشاره دارند. خروجی `is` هم همین را نشان می‌دهد: دو لیست بیرونی جدا هستند، ولی عضو اول هر دو همان شیء است.
