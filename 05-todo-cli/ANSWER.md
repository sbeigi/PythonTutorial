# پاسخ چالش ۵: مدیر کارها

نقطهٔ ورود [__main__.py](solution/todo_cli/__main__.py) آرگومان‌ها را می‌خواند و دستورات را اجرا می‌کند. [storage.py](solution/todo_cli/storage.py) فقط مسئول فایل است؛ import کردن آن چیزی را نمی‌خواند یا نمی‌نویسد.

از ریشهٔ پروژه، برای یک مسیر تازه:

~~~powershell
Push-Location .\05-todo-cli\solution
uv run python -m todo_cli --file demo.json add "Read docs"
uv run python -m todo_cli --file demo.json list
uv run python -m todo_cli --file demo.json done 1
uv run python -m todo_cli --file demo.json list
Pop-Location
~~~

~~~text
1
1 [ ] Read docs
1 [x] Read docs
~~~

فایل غایب به معنی فهرست خالی است. برای شناسهٔ ناموجود یا فایل خراب، برنامه پیام خطا را روی stderr می‌نویسد و مقدار ۱ برمی‌گرداند. خواندن فایل پیش از هر تغییری انجام می‌شود، پس فایل خراب بازنویسی نمی‌شود.
