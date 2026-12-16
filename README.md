# Paint Defect Detection

Finds defects in microscope images of paint with a YOLO model. It runs locally, with a web UI in Turkish, and can be packaged so lab users need neither Python nor Node.js.

It detects three classes: craters (*Krater*), grains (*Tanecik*) and pinholes (*Pinhol*).

## Features

- Batch analysis of TIFF, JPG, PNG and BMP images
- Adjustable model, confidence and other detection settings
- Annotated images with boxes and labels
- Excel and JSON reports, downloadable as a ZIP
- Searchable history of past runs, with rename, export and delete

## Structure

```
backend/    FastAPI server, YOLO inference, reports and file handling
frontend/   Next.js UI, exported as static files and served by the backend
scripts/    Windows packaging
```

## Run it

You need Python 3.10–3.12, Node.js 18+ and your own trained YOLO weights. **No model or image data is included.** Put your `.pt` file in `backend/models/`; its class ids must be 0 = crater, 1 = grain, 2 = pinhole.

```bash
python3 -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r backend/requirements.txt

cd frontend
npm ci
npm run build:app                  # builds the UI into backend/frontend_out
cd ..

python backend/main.py
```

Open http://127.0.0.1:8000.

For frontend work, keep the backend running and use `npm run dev` in `frontend/` (port 3000).

Uploads, results and reports are stored in `PaintDefectAnalyzer` under `%LOCALAPPDATA%` on Windows, or your home folder on macOS and Linux.

## Package for Windows

Install PyInstaller in `.venv`, then run `scripts\build_windows.bat`. The result is `dist\PaintDefectAnalyzer`.

## Tests

```bash
pip install pytest
cd backend && python -m pytest
```

## Credits

Built by Aras Fırat and [Can Yalçın](https://github.com/canyalcin1). This is a cleaned-up version of the original private repository from September 2025.
