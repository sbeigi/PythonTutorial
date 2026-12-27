# مثال‌های تکمیلی asyncio، قدم‌به‌قدم

اول [درس ۹](LESSON.md) و [چالش](README.md) را انجام بده. مثال‌های این صفحه مستقل‌اند: هر بار فقط یک قطعه را در یک فایل آزمایشی بگذار و با `uv run python scratch.py` اجرا کن. اگر تازه شروع کرده‌ای، فعلاً دو مثال اول کافی‌اند.

## ۱. با create_task کار را برای اجرا زمان‌بندی کن

```python
import asyncio

async def fetch_name():
    return "api"

async def main():
    task = asyncio.create_task(fetch_name())
    print("Scheduled")
    print(await task)

asyncio.run(main())
```

```text
Scheduled
api
```

فراخوانی `fetch_name()` فقط یک coroutine می‌سازد. `create_task` اجرای آن را به حلقهٔ رویداد می‌سپارد و یک `Task` می‌دهد. می‌توانی بین ساخت Task و `await` کار دیگری انجام بدهی. `await task` نتیجه را می‌گیرد یا خطای آن کار را به تو می‌رساند.

## ۲. لغو را درخواست کن و صبر کن تا پاک‌سازی تمام شود

```python
import asyncio

async def worker(started):
    try:
        print("Started")
        started.set()
        await asyncio.sleep(60)
    finally:
        print("Cleanup")

async def main():
    started = asyncio.Event()
    task = asyncio.create_task(worker(started))
    await started.wait()
    task.cancel()
    try:
        await task
    except asyncio.CancelledError:
        print("Cancelled")

asyncio.run(main())
```

```text
Started
Cleanup
Cancelled
```

`Event` اینجا فقط یک علامت است: `set()` به منتظرِ `wait()` خبر می‌دهد که کار شروع شده است. `cancel()` درخواست لغو می‌دهد؛ `await task` صبر می‌کند تا کار به لغو واکنش نشان دهد. `finally` قبل از رسیدن `CancelledError` به فراخواننده اجرا می‌شود. اگر برای پاک‌سازی داخل خود کار `CancelledError` را گرفتی، معمولاً بعدش دوباره با `raise` آن را بالا بفرست.

## ۳. حالا خطای یک کار را در دو روش مقایسه کن

```python
import asyncio

async def fail():
    raise ValueError("Broken")

async def sibling(go):
    try:
        await go.wait()
        print("Sibling finished")
    finally:
        print("Sibling cleanup")

async def compare_gather():
    go = asyncio.Event()
    other = asyncio.create_task(sibling(go))
    try:
        await asyncio.gather(other, fail())
    except ValueError:
        print("gather reported the error")
    go.set()
    await other

async def compare_group():
    try:
        async with asyncio.TaskGroup() as group:
            group.create_task(sibling(asyncio.Event()))
            group.create_task(fail())
    except* ValueError:
        print("TaskGroup reported the error")

async def main():
    await compare_gather()
    await compare_group()

asyncio.run(main())
```

```text
gather reported the error
Sibling finished
Sibling cleanup
Sibling cleanup
TaskGroup reported the error
```

با تنظیم پیش‌فرض `gather`، خطا فوراً به فراخواننده می‌رسد و کار دیگر خودکار لغو نمی‌شود. با علامت `go.set()` آن را آزاد می‌کنیم تا این را ببینیم. در `TaskGroup`، وقتی یکی از کارها با خطای معمولی شکست می‌خورد، گروه بقیه را لغو می‌کند و پیش از خروج منتظر پاک‌سازی‌شان می‌ماند. `except* ValueError` خطاهای از نوع `ValueError` را از گروه خطاها می‌گیرد. برای شروع همین یک کاربرد `except*` کافی است.

## ۴. یک مهلت برای چند await

```python
import asyncio

async def main():
    try:
        async with asyncio.timeout(0.02):
            await asyncio.sleep(0)
            print("Step 1")
            await asyncio.sleep(1)
            print("Step 2")
    except TimeoutError:
        print("Whole block timed out")

asyncio.run(main())
```

```text
Step 1
Whole block timed out
```

`wait_for` دور یک عملیات قرار می‌گیرد؛ `asyncio.timeout` یک مهلت مشترک برای تمام بلوک می‌گذارد. `TimeoutError` را بیرون بلوک بگیر، بعد از اینکه context manager لغو ناشی از پایان مهلت را به این خطا تبدیل کرد.

## ۵. با wait ببین کدام کار هنوز مانده است

```python
import asyncio

async def main():
    release = asyncio.Event()
    ready = asyncio.create_task(asyncio.sleep(0, result="ready"))
    waiting = asyncio.create_task(release.wait())
    await ready

    done, pending = await asyncio.wait({ready, waiting}, timeout=0)
    print(len(done), len(pending))

    release.set()
    await waiting

asyncio.run(main())
```

```text
1 1
```

`timeout=0` اینجا یعنی فقط وضعیت همین لحظه را بگیر. `wait` دو مجموعهٔ `done` و `pending` می‌دهد و با پایان مهلت، کارهای باقی‌مانده را لغو نمی‌کند. در ۳.۱۲ به `wait` خودِ Taskها را بده، نه coroutineهای خام.

## ۶. با as_completed نتیجهٔ آماده را همان موقع بگیر

```python
import asyncio

async def value(name, delay):
    await asyncio.sleep(delay)
    return name

async def main():
    jobs = [value("slow", 0.05), value("fast", 0)]
    for finished in asyncio.as_completed(jobs):
        print(await finished)

asyncio.run(main())
```

```text
fast
slow
```

در شکل سازگار با پایتون ۳.۱۲، یک `for` معمولی می‌نویسی و هر مورد را `await` می‌کنی تا نتیجهٔ بعدیِ آماده را بگیری. اگر ترتیب ورودی برای گزارش مهم است، رفتار `gather` را به یاد بیاور.

## ۷. با shield دست از انتظار بکش، نه از خود کار

```python
import asyncio

async def main():
    release = asyncio.Event()
    task = asyncio.create_task(release.wait())
    try:
        await asyncio.wait_for(asyncio.shield(task), timeout=0)
    except TimeoutError:
        print("Stopped waiting")

    print("Task cancelled:", task.cancelled())
    release.set()
    print("Task result:", await task)

asyncio.run(main())
```

```text
Stopped waiting
Task cancelled: False
Task result: True
```

اینجا `timeout=0` برای نمایش فوری پایان مهلت است. `shield` نمی‌گذارد لغوِ این انتظار به Task زیرش منتقل شود. Task را در متغیر نگه داشتیم تا بعداً نتیجه‌اش را بگیریم. اگر خودِ Task را مستقیم `cancel()` کنی، `shield` مانعش نیست.

## ۸. یک تابع معمولی را با to_thread اجرا کن

```python
import asyncio
import threading

def runs_in_worker_thread():
    return threading.current_thread() is not threading.main_thread()

async def main():
    print("Direct:", runs_in_worker_thread())
    print("Via to_thread:", await asyncio.to_thread(runs_in_worker_thread))

asyncio.run(main())
```

```text
Direct: False
Via to_thread: True
```

تابع مثال فقط نشان می‌دهد کجا اجرا شده است. در کار واقعی، `to_thread` برای تابع‌های مسدودکنندهٔ I/O مثل یک خواندن فایل همگام مفید است: اجرای آن تابع رشتهٔ حلقهٔ رویداد را اشغال نمی‌کند. توجه کن که `runs_in_worker_thread` را بدون پرانتز پاس می‌دهیم تا رشتهٔ دیگر آن را صدا بزند.

## ۹. Future: منتظر نتیجه‌ای بمان که جای دیگری آماده می‌شود

```python
import asyncio

async def main():
    loop = asyncio.get_running_loop()
    future = loop.create_future()
    print("Before:", future.done())

    loop.call_soon(future.set_result, "ready")
    print(await future)
    print("After:", future.done())

asyncio.run(main())
```

```text
Before: False
ready
After: True
```

`Task` یک coroutine را اجرا می‌کند. `Future` در این مثال فقط ظرف نتیجه است؛ `call_soon` برای بعد زمان‌بندی می‌کند که `set_result` صدا زده شود. در کد روزمره معمولاً با `await` و `Task` سروکار داری؛ ساخت مستقیم `Future` بیشتر وقتی به درد می‌خورد که بخواهی کد callbackمحور را به کدی قابل `await` وصل کنی.

مرجع: [Coroutines and Tasks در مستندات پایتون ۳.۱۲](https://docs.python.org/3.12/library/asyncio-task.html)
