@echo off
REM Builds dist\PaintDefectAnalyzer. Needs .venv with requirements + pyinstaller.
cd /d "%~dp0\.."
call .venv\Scripts\activate || exit /b 1

pushd frontend
call npm ci || exit /b 1
call npm run build:app || exit /b 1
popd

pyinstaller --noconfirm --onedir --name "PaintDefectAnalyzer" ^
  --collect-all ultralytics ^
  --collect-submodules cv2 ^
  --collect-submodules torch ^
  --add-data "backend\models;models" ^
  --add-data "backend\frontend_out;frontend_out" ^
  --paths backend ^
  backend\main.py
