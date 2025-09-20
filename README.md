# گزارش تمرین‌های MQTT

## پیش‌نیازها

- Python 3.x
- کتابخانه paho-mqtt: `pip install paho-mqtt`
- بروکر Mosquitto در حال اجرا روی localhost:1883

## تمرین 6.1: اتصال به Mosquitto

**برنامه:** `connect.py`

این برنامه به بروکر MQTT در localhost:1883 متصل می‌شود و نتیجه اتصال را چاپ می‌کند.

**نحوه اجرا:** `python connect.py`

## تمرین 6.2: MQTT Pub/Sub

**برنامه Publisher:** `publish.py`

پیام "Hello from publisher" را روی تاپیک "T/examples/pubsub" منتشر می‌کند.

**برنامه Subscriber:** `subscriber.py`

به تاپیک "T/examples/pubsub" اشتراک می‌کند و پیام‌های دریافتی را چاپ می‌کند.

**نحوه اجرا:** ابتدا subscriber را اجرا کنید، سپس publisher.

## تمرین 6.3: نشست پایدار (Persistent Session)

**برنامه:** `persistent_subscriber.py`

Subscriber اصلاح شده با `clean_session=False`، `client_id="persistent_client"`، و اشتراک با QoS 1.

این امکان دریافت پیام‌های منتشر شده در زمان آفلاین را فراهم می‌کند.

## تمرین 6.4: پیام Retained

**برنامه:** `retained_publisher.py`

پیام "online" را روی "device1/status" با `retain=True` منتشر می‌کند.

مشترکین جدید آخرین پیام retained را دریافت خواهند کرد.

## تمرین 6.5: وضعیت نشست و پرچم Will

**توضیح وضعیت نشست:**

وضعیت نشست برای کلاینت و بروکر شامل موارد زیر است:

- اشتراک‌ها
- پیام‌های ارسال شده اما تأیید نشده
- پیام‌های دریافت شده اما تأیید نشده

پیام‌های retained بخشی از وضعیت نشست نیستند.

**برنامه پرچم Will:** `will_client.py`

پیام will "offline" را روی تاپیک "device/status" با QoS 1 و retain=True تنظیم می‌کند.

زمانی که کلاینت به طور غیرمنتظره قطع شود، بروکر پیام will را منتشر می‌کند.

**برای retained کردن پیام will:** `retain=True` را در `will_set()` تنظیم کنید.

**مزایای استفاده با retained message:** پیام will به عنوان آخرین پیام خوب ذخیره می‌شود، بنابراین مشترکین جدید وضعیت "offline" را دریافت می‌کنند. زمانی که دستگاه دوباره متصل شود، می‌تواند "online" را با retain منتشر کند تا وضعیت را برای همه مشترکین به‌روزرسانی کند.

## تمرین 6.6: MQTT QoS

**سؤالات و پاسخ‌ها:**

1. اگر publisher با QoS 2 ارسال کند و subscriber با QoS 0 درخواست کند: Subscriber پیام را با QoS 0 دریافت می‌کند.

2. اگر publisher با QoS 0 ارسال کند و subscriber با QoS 2 درخواست کند: Subscriber پیام را با QoS 0 دریافت می‌کند.

سطح QoS موثر حداقل QoS publisher و QoS درخواست شده subscriber است.
