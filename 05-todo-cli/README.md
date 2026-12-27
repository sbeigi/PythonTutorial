# چالش ۵: مدیر کارها در خط فرمان

## هدف
کد را در ماژول و بسته سازمان بده و با `argparse` یک CLI واقعی بساز. [آموزش همراه](LESSON.md)

## صورت مسئله
در پوشهٔ چالش، بستهٔ `todo_cli` با فایل‌های `__init__.py`، `__main__.py` و `storage.py` بساز. `storage.py` خواندن و نوشتن JSON را انجام دهد. CLI یک گزینهٔ عمومی `--file` (پیش‌فرض `tasks.json` نسبت به پوشهٔ اجرای دستور) و سه زیرفرمان دارد:

- `add TITLE`: عنوان غیرخالی را با شناسهٔ صعودی از ۱ ذخیره کند و شناسه را چاپ کند.
- `list`: وظایف را به ترتیب شناسه به شکل `1 [ ] Read docs` یا `1 [x] Read docs` نمایش دهد. لیست خالی پیام `No tasks` بدهد.
- `done ID`: وظیفه را انجام‌شده کند؛ اگر از قبل انجام شده، همان وضعیت حفظ شود.

فایل ذخیره یک آرایه از اشیای دارای `id`، `title` و `done` باشد.

```powershell
Set-Location .\05-todo-cli
uv run python -m todo_cli --file demo.json add "Read docs"
uv run python -m todo_cli --file demo.json list
uv run python -m todo_cli --file demo.json done 1
uv run python -m todo_cli --file demo.json list
```

## معیار قبولی
- اجرای نمونه روی مسیر تازه اول `1`، سپس `1 [ ] Read docs` و در اجرای آخر `1 [x] Read docs` بدهد.
- فایل غایب لیست خالی محسوب شود. شناسهٔ ناموجود و JSON خراب پیام خطا و کد خروج غیرصفر بدهند؛ فایل خراب بازنویسی نشود.
- از پوشهٔ چالش با `python -m todo_cli` اجرا شود و import کردن ماژول ذخیره‌سازی کاری روی فایل انجام ندهد.
