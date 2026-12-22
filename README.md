# CFU Virtual Physics Laboratory

A portable, bilingual Windows laboratory that launches four interactive optics experiments from one window.

[Windows download](https://github.com/AmirMoYousefVand/Virtual-Physics-Laboratory/releases/latest) · [Release notes](RELEASE_NOTES.md) · [فارسی](#راهنمای-فارسی) · [Issues](https://github.com/AmirMoYousefVand/Virtual-Physics-Laboratory/issues)

![CFU Virtual Physics Laboratory desktop interface](docs/preview.png)

## Download and run

1. Get [`CFU_Virtual_Laboratory_v1.1.0.zip`](https://github.com/AmirMoYousefVand/Virtual-Physics-Laboratory/releases/download/v1.1.0/CFU_Virtual_Laboratory_v1.1.0.zip) from [Releases](https://github.com/AmirMoYousefVand/Virtual-Physics-Laboratory/releases/latest).
2. Extract the entire ZIP. Open `CFU_Virtual_Laboratory.exe` inside the extracted folder.
3. Choose an experiment card. Keep `simulators/`, `config/`, and `assets/` beside the launcher.

## Included experiments

| Experiment | What you can measure |
| --- | --- |
| [Young Double-Slit Simulator](https://github.com/AmirMoYousefVand/Double-slit-experiment-Simulator) | Fringe spacing and buildup of particle detections |
| [Optical SpectroMeter Simulator](https://github.com/AmirMoYousefVand/SpectroMeter-Simulator) | Diffraction angles, emission lines and prism dispersion |
| [Newton’s Rings Simulator](https://github.com/AmirMoYousefVand/Newton-Rings-Simulator) | Dark-ring diameters and lens curvature |
| [Air Wedge Experiment Simulator](https://github.com/AmirMoYousefVand/Air-Wedge-Experiment-Simulator) | Fringe spacing, spacer thickness and plate flatness |

## Features

- **Four ready-to-run experiments** · Open Young, the SpectroMeter, Newton’s Rings, or the Air Wedge from its own card.
- **Bilingual catalog** · Use Persian RTL or English, search the catalog, and filter by category.
- **Portable deployment** · Run the desktop suite from an extracted folder and use the registry to add your own simulators.

English and Persian are available in the app, with a mirrored layout for Persian.

## Run from source

Use Python 3.11 or later on Windows.

```powershell
python -m pip install -r requirements.txt
python main.py
python test_app.py
```

The launcher source reads the executables listed in `config/simulators.json`. Copy the four corresponding release EXEs into `simulators/` before running the system test or building the portable ZIP. `python build_dist.py` creates the full bundle.

To generate the standalone executable, install PyInstaller and run `python -m PyInstaller --noconfirm cfu_lab.spec`. The build output is in `dist/`.

## راهنمای فارسی

<div dir="rtl" lang="fa">

**آزمایشگاه مجازی فیزیک دانشگاه فرهنگیان**

یک آزمایشگاه قابل‌حمل و دوزبانه برای اجرای چهار شبیه‌ساز اپتیک از یک پنجره.

چهار شبیه‌ساز آماده، جست‌وجو و فیلتر، رابط فارسی راست‌به‌چپ و بستهٔ قابل‌حمل.

فایل [`CFU_Virtual_Laboratory_v1.1.0.zip`](https://github.com/AmirMoYousefVand/Virtual-Physics-Laboratory/releases/download/v1.1.0/CFU_Virtual_Laboratory_v1.1.0.zip) را کامل استخراج کنید، فایل `CFU_Virtual_Laboratory.exe` را باز کنید و کارت آزمایش را انتخاب کنید.

کد برنامه تحت [مجوز MIT](LICENSE) منتشر شده است.

</div>

## License and credits

The application code is licensed under the [MIT License](LICENSE). The bundled fonts use the SIL Open Font License 1.1. See [Vazirmatn](assets/fonts/Vazirmatn-OFL.txt) and [Space Grotesk](assets/fonts/SpaceGrotesk-OFL.txt).
Each bundled simulator retains its own license and credit notices.

## Contributors and contact

Maintainer · **Amir Mohammad Yousefvand**, Farhangian University, Shahid Bahonar Campus, Arak.
Release engineering, interface refinements, verification and documentation assistance · **OpenAI Codex**.

Use [GitHub Issues](https://github.com/AmirMoYousefVand/Virtual-Physics-Laboratory/issues) for bugs, questions, and feedback.
