# درس ۹: چند انتظار را هم‌زمان مدیریت کن

اگر با `Task` در C# کار کرده‌ای، `await` آشناست. تفاوت مهم اینجاست: صدا زدن یک تابع `async def` در پایتون فقط یک coroutine می‌سازد و هنوز بدنه را شروع نمی‌کند. باید آن را `await` کنی یا اجرای آن را به سازوکاری مثل `gather` بسپاری.

## چه زمانی بدنه اجرا می‌شود؟

```python
import asyncio

async def fetch_name():
    print("Started")
    await asyncio.sleep(0)
    return "api"

async def main():
    job = fetch_name()
    print("Created")
    name = await job
    print(name)

asyncio.run(main())
```

```text
Created
Started
api
```

`asyncio.run` حلقهٔ رویداد را برای اجرای coroutine اصلی راه می‌اندازد. `await` نتیجهٔ عملیاتی را می‌گیرد که می‌توان منتظرش ماند و اگر عملیات آماده نباشد، حلقه می‌تواند در این فاصله کار دیگری اجرا کند. `asyncio.sleep` برای شبیه‌سازی انتظار مناسب است؛ `time.sleep` حلقه را مسدود می‌کند. دو `await` پشت‌سرهم به‌خودی‌خود دو عملیات را هم‌زمان نمی‌کنند.

## ترتیب تحویل نتیجه می‌تواند با ترتیب پایان فرق کند

```python
import asyncio

async def main():
    second_has_finished = asyncio.Event()

    async def first():
        await second_has_finished.wait()
        print("Finished first")
        return "first"

    async def second():
        print("Finished second")
        second_has_finished.set()
        return "second"

    results = await asyncio.gather(first(), second())
    print(results)

asyncio.run(main())
```

```text
Finished second
Finished first
['first', 'second']
```

`gather` coroutineهای ورودی را برای اجرا زمان‌بندی می‌کند و نتیجه‌های موفق را به ترتیب آرگومان‌ها برمی‌گرداند. `Event` در این مثال فقط ترتیب پایان را قطعی می‌کند: اولی منتظر علامت دومی است. در چالش به `Event` نیازی نداری. اگر coroutineها را در یک لیست ساخته‌ای، `gather(*jobs)` اعضای لیست را به آرگومان‌های جدا تبدیل می‌کند؛ `gather(jobs)` خود لیست را به‌عنوان یک آرگومان می‌فرستد.

## اول نوبت بگیر، بعد ساعت را راه بینداز

```python
import asyncio

async def main():
    gate = asyncio.Semaphore(1)

    async def work():
        async with gate:
            try:
                await asyncio.wait_for(asyncio.sleep(10), timeout=0.01)
            except TimeoutError:
                return "Timed out"
            return "Done"

    print(await work())
    print("Slot available:", not gate.locked())

asyncio.run(main())
```

```text
Timed out
Slot available: True
```

`Semaphore(1)` فقط یک مجوز هم‌زمان دارد. `async with gate` اگر مجوز آزاد نباشد منتظر می‌ماند و در خروج از بلوک، حتی با `return` یا خطا، مجوز را پس می‌دهد. `wait_for` در این مثال پس از گرفتن مجوز شروع می‌شود؛ اگر مهلت تمام شود، عملیات انتظار را لغو می‌کند و `TimeoutError` می‌دهد. گرفتن این خطا داخل همان بررسی، اجازه می‌دهد `gather` نتیجهٔ آن بررسی و بقیه را کنار هم برگرداند.

برای [چالش](README.md)، دو سرویس سالم با محدودیت یک بررسی هم‌زمان انتخاب کن. تأخیر هرکدام کمتر از مهلت باشد، ولی مجموع دو تأخیر بیشتر. اگر هر دو موفق شوند، مدت صف وارد حساب مهلت نشده است.

## یک مجوز یعنی چه؟

```python
import asyncio

async def worker(name, gate):
    async with gate:
        print(f"{name}: start")
        await asyncio.sleep(0.01)
        print(f"{name}: end")

async def main():
    gate = asyncio.Semaphore(1)
    await asyncio.gather(worker("A", gate), worker("B", gate))

asyncio.run(main())
```

```text
A: start
A: end
B: start
B: end
```

هر دو کار به `gather` داده شده‌اند، اما با یک مجوز، دومی تا خروج اولی وارد بلوک نمی‌شود. حالا فقط عدد را به `2` تغییر بده: این بار هر دو پیام `start` را قبل از پیام‌های `end` می‌بینی.

## قدم آخر: صف جزو مهلت هست یا نه؟

این بار از اول هیچ مجوز آزادی نمی‌گذاریم تا صف را بدون ساختن دو تابعِ کار شبیه‌سازی کنیم. در بخش دوم، `sleep(0)` فقط نمایندهٔ یک کار کوتاه است.

```python
import asyncio

async def main():
    gate = asyncio.Semaphore(0)
    try:
        await asyncio.wait_for(gate.acquire(), timeout=0.01)
    except TimeoutError:
        print("Queue: timeout")

    gate.release()
    async with gate:
        await asyncio.wait_for(asyncio.sleep(0), timeout=1)
        print("Work: done")

asyncio.run(main())
```

```text
Queue: timeout
Work: done
```

حالت اول فقط منتظر مجوز بود و همان انتظار از مهلت گذشت. در حالت دوم، قبل از `wait_for` وارد `async with gate` شدیم؛ حالا فقط خود کار زمان‌سنجی می‌شود. در برنامهٔ واقعی معمولاً از تعداد مجوز مثبت شروع می‌کنی و کار قبلی با خروج از بلوک مجوزش را پس می‌دهد. همین جای قرار گرفتن `wait_for` را در [چالش](README.md) پیاده کن.

بعد از حل چالش، اگر خواستی سراغ [مثال‌های تکمیلی asyncio](EXTRA.md) برو. آن تمرین‌ها برای حل چالش لازم نیستند.
