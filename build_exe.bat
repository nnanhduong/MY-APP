@echo off
echo Installing PyWebView and PyInstaller...
pip install pywebview pyinstaller
echo Building GhiChuNhanh.exe ...
pyinstaller --noconsole --onefile --icon=app.ico --add-data "index.html;." --name "GhiChuNhanh" main.py
echo Done! Check dist${exeCfg.slug}.exe
pause
