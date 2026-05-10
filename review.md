# Code Review: rhythmbox-local-logger

## 1. باگ‌های Critical

### 1.1 — نوشتن CSV بدون استفاده از `csv` module

نوشتن دستی CSV با string interpolation باعث می‌شود هر متادیتایی که شامل `"` یا `,` باشد فایل خروجی را خراب کند.

**مثال‌های مشکل‌ساز:**
- عنوان: `Hello, World` ← ستون اضافه ایجاد می‌کند
- عنوان: `Said "Hello"` ← quoting را می‌شکند

**راه‌حل:** از `csv` module استاندارد پایتون استفاده کن. این module به‌صورت خودکار quoting، escaping و line termination را مدیریت می‌کند.

### 1.2 — مقادیر `None` در متادیتا

متد `get_string()` ممکن است `None` برگرداند نه `""`. در این صورت string interpolation با `TypeError` crash می‌کند.

**راه‌حل:** برای تمام فراخوانی‌های `get_string()` از fallback `or ""` استفاده کن.

### 1.3 — عدم ساخت دایرکتوری لاگ

اگر مسیر `log_file_path` در `config.json` به پوشه‌ای اشاره کند که وجود ندارد، پلاگین بی‌صدا crash می‌کند.

**مثال:** اگر کاربر `~/logs/music/history.csv` را تنظیم کند و پوشه `~/logs/music/` وجود نداشته باشد، هر بار که پلاگین بخواهد لاگ بنویسد با `FileNotFoundError` شکست می‌خورد.

**راه‌حل:** در `load_config()` پس از تعیین مسیر نهایی فایل لاگ، دایرکتوری را با `os.makedirs(..., exist_ok=True)` بساز.

## 2. باگ‌های Medium

### 2.1 — اعتبارسنجی مقادیر `config.json`

مقادیر `config.json` بدون هیچ بررسی‌ای پذیرفته می‌شوند:

- `playback_threshold_percent: 200` ← شرط threshold هرگز برقرار نمی‌شود و لاگ اتفاق نمی‌افتد
- `playback_threshold_percent: 0` ← هر `elapsed-changed` یک لاگ ثبت می‌کند
- `log_file_path` برابر یک دایرکتوری ← همه write‌ها شکست می‌خورند

**راه‌حل:** در `load_config()` مقدار threshold را به بازه ۱ تا ۱۰۰ محدود کن و بررسی کن که `log_file_path` یک دایرکتوری نباشد.

### 2.2 — مقاوم‌سازی `do_deactivate()`

اگر `do_activate()` در حین اجرا با خطا متوقف شود و `do_deactivate()` فراخوانی شود، `disconnect()` روی handler ID ای که هرگز ایجاد نشده crash می‌کند.

**راه‌حل:** پیش از فراخوانی `disconnect()` وجود هر handler را با `hasattr()` بررسی کن.

## 3. مستندسازی

### 3.1 — رفتار Seek مستند نشده

اگر کاربر آهنگ را به threshold برساند و لاگ ثبت شود، سپس به ابتدای آهنگ seek کند، آهنگ دوباره لاگ نخواهد شد. این رفتار intentional است اما در `README.md` مستند نشده.

**راه‌حل:** در بخش Technical Details توضیح بده که پس از ثبت لاگ، seek به عقب باعث ثبت مجدد نمی‌شود.

## 4. فایل‌های دیگر

### 4.1 — فیلد `Authors` در `.plugin`

مقدار فعلی `gemini` نام یک مدل هوش مصنوعی است نه یک شخص. باید با نام واقعی نگهدارنده پروژه جایگزین شود.

### 4.2 — به‌روزرسانی `.gitignore`

فایل `.gitignore` فعلی فقط bytecodeهای پایتون را پوشش می‌دهد. موارد زیر باید اضافه شوند:
- `*.log`
- `*.egg-info/`
- `dist/` و `build/`
- `.DS_Store`
- `venv/` و `env/`
- `.pytest_cache/`