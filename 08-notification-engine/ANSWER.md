# پاسخ چالش ۸: موتور اعلان و تست

[کد پاسخ](notification_answer.py) قرارداد `Sender` را با `Protocol` تعریف می‌کند. هر دو فرستنده متد `send` را دارند و نیازی به ارث‌بری ندارند. `notify` اول پیام را بررسی می‌کند، بعد گیرنده‌ها را یکی‌یکی پیمایش می‌کند تا ترتیب ارسال عوض نشود. [تست‌ها](test_answer_notifications.py) موفقیت، ورودی بدون گیرنده و رد پیام سفید پیش از اولین ارسال را بررسی می‌کنند.

~~~powershell
uv run python .\08-notification-engine\notification_answer.py
uv run --with pytest python -m pytest -q .\08-notification-engine\test_answer_notifications.py
~~~

خروجی اجرای اسکریپت:

~~~text
2
[('Ava', 'Ready'), ('Ali', 'Ready')]
~~~
