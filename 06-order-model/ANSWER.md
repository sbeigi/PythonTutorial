# پاسخ چالش ۶: مدل سفارش و انبار

کد در [answer.py](answer.py) است. `Product` و `OrderLine` هنگام ساخت اعتبارسنجی می‌شوند. `Order` با `default_factory=list` برای هر سفارش لیست جدا دارد. `reserve` ابتدا تعداد لازم را برای هر کد جمع می‌زند، بعد موجودی همه را کنترل می‌کند و فقط در صورت موفقیت، مقادیر را کم می‌کند.

~~~powershell
uv run python .\06-order-model\answer.py
~~~

~~~text
750
True {'PEN': 1}
False {'PEN': 1}
~~~
