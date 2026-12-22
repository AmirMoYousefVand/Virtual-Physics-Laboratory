# CFU Virtual Physics Laboratory

[Open in browser](https://amirmoyousefvand.github.io/Virtual-Physics-Laboratory/?lang=en) · [Windows releases](https://github.com/AmirMoYousefVand/Virtual-Physics-Laboratory/releases) · [فارسی](README-fa.md) · [Release guide](RELEASE_NOTES.md)

A bilingual experiment catalog and portable Windows launcher for the CFU optics laboratory. Students can use the web catalog from a phone, tablet or desktop, or keep all four Windows simulations together for offline classes.

![Browser workbench screenshot](docs/web-en.png)

Desktop preview · [PNG](docs/preview.png)

- [Start using the laboratory](#start-using-the-laboratory)
- [Capabilities](#capabilities)
- [How the model works](#how-the-model-works)
- [Suggested lab procedure](#suggested-lab-procedure)
- [Source and build](#source-and-build)
- [License and assets](#license-and-assets)
- [Contributors](#contributors)
- [Support and repository](#support-and-repository)

## Start using the laboratory

### Browser

The static catalog works in a current phone, tablet or desktop browser. Switch between Persian RTL and English LTR, then open an experiment from its card.



For development or offline review, run `python -m http.server 8000 --directory docs` · [localhost:8000](http://localhost:8000/)
The CFU catalog uses the published project paths to open sibling sites.

### Windows

Download [`CFU_Virtual_Laboratory_v1.1.0.zip`](https://github.com/AmirMoYousefVand/Virtual-Physics-Laboratory/releases/download/v1.1.0/CFU_Virtual_Laboratory_v1.1.0.zip) · [v1.1.0](https://github.com/AmirMoYousefVand/Virtual-Physics-Laboratory/releases/tag/v1.1.0)

Extract the complete ZIP and run `CFU_Virtual_Laboratory.exe`. Keep `config/`, `assets/` and `simulators/` next to the launcher. Open a card to run its simulator.

## Capabilities
- **Catalog.** Four bilingual experiment cards with summaries, direct links to the individual repositories and browser workbenches, and a single Windows package link.
- **Desktop navigation.** Search titles and descriptions, filter by category, switch RTL/LTR, and launch an installed simulator or focus its existing window from the corresponding card.
- **Portable layout.** The launcher reads `config/simulators.json` and resolves the EXEs under `simulators/`. Asset and application metadata travel with the launcher. The catalog includes custom entries through the desktop add-simulator interface.
- **Web access.** The GitHub Pages catalog opens the experiments in the browser. Each linked bench has its own physics model and controls. Desktop-only registry, local EXE launching and process indicators remain part of the Windows application.


## Included experiments

| Experiment | Main measurement | Browser |
| --- | --- | --- |
| [Young Double-Slit Simulator](https://github.com/AmirMoYousefVand/Double-slit-experiment-Simulator) | Fringe spacing and detection distributions | [Open](https://amirmoyousefvand.github.io/Double-slit-experiment-Simulator/?lang=en) |
| [Optical SpectroMeter Simulator](https://github.com/AmirMoYousefVand/SpectroMeter-Simulator) | Emission angles, wavelengths and dispersion | [Open](https://amirmoyousefvand.github.io/SpectroMeter-Simulator/?lang=en) |
| [Newton’s Rings Simulator](https://github.com/AmirMoYousefVand/Newton-Rings-Simulator) | Dark-ring diameters and lens curvature | [Open](https://amirmoyousefvand.github.io/Newton-Rings-Simulator/?lang=en) |
| [Air Wedge Experiment Simulator](https://github.com/AmirMoYousefVand/Air-Wedge-Experiment-Simulator) | Fringe spacing, spacer thickness and flatness | [Open](https://amirmoyousefvand.github.io/Air-Wedge-Experiment-Simulator/?lang=en) |


## How the model works

The catalog groups four complementary topics. Young’s experiment connects path difference, diffraction and coherence, the spectrometer introduces angular spectral measurement and dispersion, Newton’s rings use a curved thin film, and the air wedge uses a thickness gradient across plane plates. Each experiment has its own lab procedure and model documentation.




## Suggested lab procedure

Choose a card that matches the lab topic. In a class, run the first measurement on the browser bench, then use the optional desktop instruments or export workflow for the report. Keep the release directory intact for offline use.

## Source and build

`config/` defines the catalog and versions. `core/` handles configuration, localization and native process tracking. `ui/` presents cards, search, filters and dialogs. The Windows package is staged by `build_dist.py`; the static catalog lives in `docs/`.

Use Python 3.11 with Tk available. These commands install the listed dependencies in a local virtual environment: Copy the four current simulator EXEs into `simulators/` before running the system test or building the bundle.

```powershell
git clone https://github.com/AmirMoYousefVand/Virtual-Physics-Laboratory.git
cd Virtual-Physics-Laboratory
python -m venv .venv
.venv\Scripts\python -m pip install -r requirements.txt
.venv\Scripts\python main.py
.venv\Scripts\python test_app.py
```

To rebuild the Windows executable:

```powershell
.venv\Scripts\python -m pip install pyinstaller
.venv\Scripts\python -m PyInstaller --noconfirm cfu_lab.spec
```

Output files are placed under `dist/`. Run `python build_dist.py` after building the launcher to stage and archive the portable bundle.


## License and assets

The application code is distributed under the [MIT License](LICENSE). Vazirmatn and Space Grotesk are distributed under the SIL Open Font License 1.1. Browser dependencies retain their notices under `docs/web-assets/`.

## Contributors

- **Amir Mohammad Yousefvand** — project author and maintainer.
- **OpenAI Codex** — web implementation, documentation and verification assistance.

## Support and repository

Use [GitHub Issues](https://github.com/AmirMoYousefVand/Virtual-Physics-Laboratory/issues) to provide reproduction steps, locale, OS/browser version, viewport size and expected behavior. [Project repository](https://github.com/AmirMoYousefVand/Virtual-Physics-Laboratory)
