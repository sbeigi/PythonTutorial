# درس ۵: از اسکریپت ساده تا ابزار خط فرمان

وقتی کار با فایل و خواندن دستورهای کاربر در یک فایل جمع شود، تست و پیدا کردن خطا سخت‌تر می‌شود. در این تمرین CLI فقط تصمیم می‌گیرد چه کاری انجام شود؛ خواندن و نوشتن فایل را به یک ماژول جدا می‌سپاری.

## ماژول، بسته و نقطهٔ ورود

هر فایل `.py` یک ماژول است. پوشه‌ای که `__init__.py` دارد یک بستهٔ معمولی پایتون است و آن فایل می‌تواند خالی باشد. مثلاً در بستهٔ `greetings`، دستور `from .messages import format_name` می‌گوید `format_name` را از `messages.py` در همین بسته بگیر. نقطه یعنی «نسبت به بستهٔ فعلی». اگر فایلی با چنین importی را مستقیم اجرا کنی، پایتون زمینهٔ بسته را ندارد؛ از پوشهٔ والد با `python -m greetings` اجرا کن تا `greetings/__main__.py` نقش نقطهٔ ورود را داشته باشد.

این مثال را در `greet.py` بگذار:

```python
def main():
    print("Running main")

if __name__ == "__main__":
    main()
```

اجرای `uv run python greet.py`:

```text
Running main
```

اجرای `uv run python -c "import greet"` خروجی ندارد. پایتون هنگام import دستورهای سطح بالای ماژول را اجرا می‌کند، اما این شرط رد می‌شود: `__name__` آنجا `"greet"` است. به همین دلیل خواندن فایل یا شروع برنامه را داخل تابع می‌گذاریم.

## یک بستهٔ واقعی را با گزینهٔ ‎-m اجرا کن

در یک پوشهٔ آزمایشی، پوشه‌ای به نام `mini_greet` بساز. داخلش یک `__init__.py` خالی و این دو فایل را بگذار:

`messages.py`

```python
def greeting(name):
    return f"Hi, {name}"
```

`__main__.py`

```python
from .messages import greeting

print(greeting("Sara"))
```

از پوشهٔ والد `mini_greet`، با پایتون محیط پروژه `python -m mini_greet` را اجرا کن:

```text
Hi, Sara
```

با `-m`، پایتون می‌داند `__main__.py` عضو کدام بسته است و می‌تواند نقطه در `.messages` را تفسیر کند. اگر همان فایل را مستقیم با `python mini_greet/__main__.py` اجرا کنی، نتیجه `ImportError` است؛ پایتون آن را فایل مستقل می‌بیند.

## گزینهٔ عمومی و زیرفرمان

```python
import argparse

parser = argparse.ArgumentParser(prog="greet")
parser.add_argument("--prefix", default="Hello")

commands = parser.add_subparsers(dest="command", required=True)
greet = commands.add_parser("say")
greet.add_argument("name")
greet.add_argument("--times", type=int, default=1)

args = parser.parse_args(["--prefix", "Hi", "say", "Sara", "--times", "2"])
print(args.command, args.times)
for _ in range(args.times):
    print(f"{args.prefix}, {args.name}")
```

```text
say 2
Hi, Sara
Hi, Sara
```

به `parse_args` یک لیست صریح دادیم تا مثال بدون آرگومان ترمینال اجرا شود. در برنامهٔ واقعی `parse_args()` آرگومان‌های خط فرمان را می‌خواند. `dest="command"` نام زیرفرمان را در `args.command` می‌گذارد و `required=True` داشتن زیرفرمان را اجباری می‌کند. نام `Sara` یک ورودی جایگاهی است. `--prefix` متعلق به parser اصلی است و در این ساختار قبل از `say` می‌آید. `--times` متعلق به زیرفرمان است و بعد از آن می‌آید. `type=int` متن `"2"` را به عدد تبدیل می‌کند؛ اگر به‌جایش `two` بدهی، parser پیام خطا روی stderr می‌دهد و با کد ۲ خارج می‌شود. در حلقه، `_` فقط یک اسم قراردادی برای مقداری است که به آن نیاز نداریم.

## متن خطا و کد خروج دو چیز جدا هستند

```python
import sys

def main():
    print("Record not found", file=sys.stderr)
    return 1

if __name__ == "__main__":
    raise SystemExit(main())
```

```text
Record not found
```

این پیام روی stderr است. اگر مثال را به‌عنوان اسکریپت اجرا کنی، کد خروج ۱ است؛ در PowerShell، `$LASTEXITCODE` آن را نشان می‌دهد. `return 1` به‌تنهایی فقط مقدار تابع است. `SystemExit(1)` آن را کد خروج فرایند می‌کند. در [چالش](README.md) فایل غایب می‌تواند حالت شروع عادی باشد؛ فایل موجود با JSON خراب خطاست و نباید با فایل خالی جایگزین شود.
