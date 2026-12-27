# پاسخ چالش ۷: پردازش جریانی لاگ

[answer.py](answer.py) فایل را خط‌به‌خط می‌خواند. `enumerate` پیش از فیلتر شمارهٔ خط را تعیین می‌کند. تابع `iter_errors` با `yield` هر خطای معتبر را همان‌موقع تحویل می‌دهد و `islice` فقط دو مورد می‌خواهد.

~~~powershell
uv run python .\07-streaming-logs\answer.py .\07-streaming-logs\answer-sample.log.txt
~~~

~~~text
2: First failure
5: Second failure
~~~
