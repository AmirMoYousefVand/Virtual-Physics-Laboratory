<div dir="rtl" lang="fa">

# آزمایشگاه مجازی فیزیک دانشگاه فرهنگیان

[باز کردن نسخهٔ وب](https://amirmoyousefvand.github.io/Virtual-Physics-Laboratory/?lang=fa) · [انتشارهای ویندوز](https://github.com/AmirMoYousefVand/Virtual-Physics-Laboratory/releases) · [English](README.md) · [راهنمای انتشار](RELEASE_NOTES.md)

فهرست دوزبانهٔ آزمایش‌ها و لانچر قابل‌حمل ویندوز برای آزمایشگاه اپتیک دانشگاه فرهنگیان. دانشجو می‌تواند از فهرست وب در گوشی، تبلت یا رایانه استفاده کند یا بستهٔ ویندوز هر چهار شبیه‌ساز را برای کلاس آفلاین نگه دارد.

![تصویر کارگاه مرورگر](docs/web-fa.png)

تصویر نسخهٔ دسکتاپ · [PNG](docs/preview.png)

- [شروع کار](#شروع-کار)
- [قابلیت‌ها](#قابلیت‌ها)
- [مبانی علمی](#مبانی-علمی)
- [دستورکار پیشنهادی](#دستورکار-پیشنهادی)
- [کد و ساخت](#کد-و-ساخت)
- [مجوز و دارایی‌ها](#مجوز-و-دارایی‌ها)
- [مشارکت‌کنندگان](#مشارکت‌کنندگان)
- [ارتباط و مخزن](#ارتباط-و-مخزن)

## شروع کار

### مرورگر

فهرست ایستا در مرورگر به‌روز گوشی، تبلت و رایانه اجرا می‌شود. فارسی راست‌به‌چپ یا انگلیسی چپ‌به‌راست را انتخاب کنید و آزمایش را از کارت آن باز کنید.



برای توسعه یا بررسی محلی، این فرمان را اجرا کنید. `python -m http.server 8000 --directory docs` · [localhost:8000](http://localhost:8000/)
فهرست CFU برای بازکردن کارگاه‌ها از مسیرهای پروژه در Pages استفاده می‌کند.

### ویندوز

دریافت [`CFU_Virtual_Laboratory_v1.1.0.zip`](https://github.com/AmirMoYousefVand/Virtual-Physics-Laboratory/releases/download/v1.1.0/CFU_Virtual_Laboratory_v1.1.0.zip) · [v1.1.0](https://github.com/AmirMoYousefVand/Virtual-Physics-Laboratory/releases/tag/v1.1.0)

کل ZIP را استخراج و `CFU_Virtual_Laboratory.exe` را اجرا کنید. پوشه‌های `config/`، `assets/` و `simulators/` باید کنار لانچر بمانند. با کارت آزمایش، شبیه‌ساز مربوط را باز کنید.

## قابلیت‌ها
- **فهرست.** چهار کارت دوزبانه با معرفی آزمایش، پیوند مستقیم به مخزن و میز کار وب و یک پیوند مشترک بستهٔ ویندوز.
- **ناوبری دسکتاپ.** جست‌وجوی نام و توضیح، فیلتر موضوعی، جابه‌جایی فارسی و انگلیسی و اجرای شبیه‌ساز یا فوکوس‌دادن به پنجرهٔ بازِ همان شبیه‌ساز از کارت مربوط.
- **ساختار قابل‌حمل.** لانچر `config/simulators.json` را می‌خواند و فایل‌های اجرایی در `simulators/` را پیدا می‌کند. دارایی‌ها و تنظیمات کنار لانچر می‌مانند. رابط دسکتاپ امکان ثبت شبیه‌ساز دلخواه را نیز دارد.
- **دسترسی وب.** فهرست Pages آزمایش‌ها را در مرورگر باز می‌کند. هر کارگاه مدل و کنترل‌های خودش را دارد. ثبت برنامهٔ محلی، اجرای EXE و نشانگر فرایند در نسخهٔ ویندوز در دسترس‌اند.


## آزمایش‌های بسته

| آزمایش | اندازه‌گیری اصلی | کارگاه وب |
| --- | --- | --- |
| [شبیه‌ساز آزمایش دوشکاف تامس یانگ](https://github.com/AmirMoYousefVand/Double-slit-experiment-Simulator) | فاصلهٔ نوار و توزیع ثبت‌ها | [باز کردن](https://amirmoyousefvand.github.io/Double-slit-experiment-Simulator/?lang=fa) |
| [شبیه‌ساز طیف‌سنج اپتیکی و توری پراش](https://github.com/AmirMoYousefVand/SpectroMeter-Simulator) | زاویه و طول موج گسیل و پاشندگی | [باز کردن](https://amirmoyousefvand.github.io/SpectroMeter-Simulator/?lang=fa) |
| [شبیه‌ساز آزمایش حلقه‌های نیوتون](https://github.com/AmirMoYousefVand/Newton-Rings-Simulator) | قطر حلقهٔ تاریک و انحنای عدسی | [باز کردن](https://amirmoyousefvand.github.io/Newton-Rings-Simulator/?lang=fa) |
| [شبیه‌ساز آزمایش گوهٔ هوا](https://github.com/AmirMoYousefVand/Air-Wedge-Experiment-Simulator) | فاصلهٔ نوار، ضخامت فاصله‌گذار و تختی | [باز کردن](https://amirmoyousefvand.github.io/Air-Wedge-Experiment-Simulator/?lang=fa) |


## مبانی علمی

فهرست چهار موضوع مکمل را گرد هم می‌آورد. یانگ اختلاف راه، پراش و همدوسی را پیوند می‌دهد. طیف‌سنج اندازه‌گیری زاویه‌ای و پاشندگی را معرفی می‌کند. حلقه‌های نیوتون از لایهٔ نازک زیر عدسی خمیده و گوهٔ هوا از افزایش ضخامت میان دو تیغهٔ تخت استفاده می‌کنند. هر آزمایش دستورکار و مدل مستقل دارد.




## دستورکار پیشنهادی

کارت مربوط به درس را انتخاب کنید. برای کلاس، اندازه‌گیری اول را در کارگاه مرورگر انجام دهید و برای گزارش از ابزارها یا خروجی‌های دسکتاپ هم استفاده کنید. برای اجرای آفلاین، ساختار پوشهٔ بسته را حفظ کنید.

## کد و ساخت

فهرست و شمارهٔ نسخه‌ها در `config/` تعریف می‌شوند. `core/` تنظیمات، زبان و ردیابی فرایند را مدیریت می‌کند. کارت‌ها، جست‌وجو، فیلتر و گفت‌وگوها در `ui/` هستند. `build_dist.py` بستهٔ ویندوز را می‌سازد و فهرست ایستا در `docs/` قرار دارد.

از پایتون ۳٫۱۱ به‌همراه Tk استفاده کنید. دستورهای زیر وابستگی‌ها را در یک محیط مجازی محلی نصب می‌کنند. چهار EXE منطبق با فهرست را پیش از آزمون سیستمی یا ساخت بسته در `simulators/` قرار دهید.

```powershell
git clone https://github.com/AmirMoYousefVand/Virtual-Physics-Laboratory.git
cd Virtual-Physics-Laboratory
python -m venv .venv
.venv\Scripts\python -m pip install -r requirements.txt
.venv\Scripts\python main.py
.venv\Scripts\python test_app.py
```

برای ساخت دوبارهٔ فایل اجرایی ویندوز از این دستورها استفاده کنید.

```powershell
.venv\Scripts\python -m pip install pyinstaller
.venv\Scripts\python -m PyInstaller --noconfirm cfu_lab.spec
```

خروجی در `dist/` قرار می‌گیرد. بعد از ساخت لانچر، `python build_dist.py` فایل‌ها را کنار هم می‌گذارد و ZIP قابل‌حمل را می‌سازد.


## مجوز و دارایی‌ها

کد برنامه تحت [مجوز MIT](LICENSE) منتشر شده است. قلم‌های وزیرمتن و Space Grotesk با مجوز SIL Open Font 1.1 توزیع می‌شوند. اعلان مجوز وابستگی‌های وب زیر `docs/web-assets/` موجود است.

## مشارکت‌کنندگان

- **امیرمحمد یوسف‌وند** — نویسنده و نگهدارندهٔ پروژه.
- **OpenAI Codex** — همکاری در پیاده‌سازی وب، مستندات و آزمون.

## ارتباط و مخزن

برای گزارش مشکل، مراحل بازتولید، زبان، نسخهٔ سیستم یا مرورگر، اندازهٔ صفحه و رفتار مورد انتظار را درج کنید. [Issues](https://github.com/AmirMoYousefVand/Virtual-Physics-Laboratory/issues) · [مخزن پروژه](https://github.com/AmirMoYousefVand/Virtual-Physics-Laboratory)

</div>
