@echo off
set TESI_WORLD=factorio-testworld-v2
"%~dp0..\..\.venv\Scripts\python.exe" "%~dp0testworld.py" save
pause
