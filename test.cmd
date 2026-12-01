@echo off
rem Run the whole test suite:  test   (or  .\test  in PowerShell)
rem Extra arguments go to pytest, for example:  test tests\test_s4_enemies.py
cd /d "%~dp0"
uv run python -m pytest -q %*
exit /b %ERRORLEVEL%
