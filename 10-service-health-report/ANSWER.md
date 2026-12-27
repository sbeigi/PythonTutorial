# پاسخ چالش ۱۰: گزارش سلامت سرویس‌ها

[ورودی](report_input.py) کل فایل را اعتبارسنجی می‌کند. [بررسی و گزارش](report_checks.py) سرویس‌ها را با مهلت جداگانه بررسی می‌کند و سه شمارنده را همیشه در خروجی می‌گذارد. [CLI](report_answer.py) این بخش‌ها را به هم وصل می‌کند و تنها پس از اعتبارسنجی ورودی و گزینه‌ها سراغ نوشتن خروجی می‌رود. نام‌ها پس از حذف فاصله‌های دو سر مقایسه می‌شوند. تست‌ها در [test_answer_report.py](test_answer_report.py) هستند.

~~~powershell
uv run python .\10-service-health-report\report_answer.py .\10-service-health-report\answer-services.json --timeout 0.1 --limit 2 --output .\10-service-health-report\answer-report.json
$LASTEXITCODE
Get-Content .\10-service-health-report\answer-report.json
uv run --with pytest python -m pytest -q .\10-service-health-report\test_answer_report.py
~~~

نمونهٔ بالا گزارش معتبر با کد خروج `1` می‌دهد. بخش `counts` برابر `{"ok": 1, "unhealthy": 1, "timeout": 1}` است و نتیجه‌های `api`، `db` و `cache` به ترتیب ورودی می‌آیند. اگر همه سالم باشند، کد `0` است. برای ورودی یا پارامتر نامعتبر و خطای فایل، کد `2` است.
