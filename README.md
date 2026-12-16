# Paint Defect Detection

Finds defects in microscope images of paint with a YOLO model. It runs locally, with a web UI in Turkish, and can be packaged so lab users need neither Python nor Node.js.

It detects three classes: craters (*Krater*), grains (*Tanecik*) and pinholes (*Pinhol*).

## Features

- Batch analysis of TIFF, JPG, PNG and BMP images
- Adjustable model, confidence and other detection settings
- Annotated images with boxes and labels
- Excel and JSON reports, downloadable as a ZIP
- Searchable history of past runs, with rename, export and delete

## Results

The detector is a YOLO11s model fine-tuned from pretrained weights on about 500 hand-labelled microscope images. Scores are for the best checkpoint on the validation images:

| Metric | Score |
|---|---|
| mAP50 | 0.706 |
| mAP50-95 | 0.447 |
| Precision | 0.665 |
| Recall | 0.638 |

![Validation mAP50 and mAP50-95 over 100 training epochs](docs/training.svg)

**Training:** 100 epochs at 640 px, batch size 16, SGD. YOLO's augmentation was applied during training, including mosaic, flips, scaling and rotations of up to 10°.

**Limitations:** the model misses roughly a third of labelled defects, and about a third of its detections are wrong, so its output needs a human check. The dataset is small, and there was no separate test set behind these numbers: they come from the same validation images used to pick the checkpoint. More labelled data is the obvious next step.

The weights and images are not published.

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
