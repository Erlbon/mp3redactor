@echo off
REM Builds a standalone Windows .exe using PyInstaller.
REM Run this from a Windows machine with Python 3.10+ installed.
REM
REM Ported from the epub tool's build_exe.bat: checks the result of every
REM step and stops with a clear message on failure, uses "python -m
REM PyInstaller" rather than the bare "pyinstaller" command (avoids a
REM common failure where pip installs the console script into a Scripts
REM folder that isn't on PATH, especially for a per-user Python install).
REM
REM One difference from the epub tool: mp3val.exe and keyfinder-cli.exe
REM are external binaries this app shells out to via subprocess, not
REM data assets -- so they are NOT passed through --add-data. With
REM --onefile, --add-data content gets unpacked to a temp folder at
REM runtime, not next to the actual .exe, and core/tool_locator.py looks
REM for tools\ next to the exe itself. So they're copied into dist\tools
REM as a separate step after the build instead. See README.md for where
REM to get those two binaries.

cd /d "%~dp0"
echo Working directory: %cd%
echo.

echo Checking for Python...
python --version
if errorlevel 1 (
    echo.
    echo ERROR: "python" was not found on your PATH.
    echo Install Python 3.10+ from python.org and make sure to check
    echo "Add python.exe to PATH" during installation, then try again.
    pause
    exit /b 1
)
echo.

echo Installing dependencies ^(this can take a minute the first time^)...
python -m pip install --upgrade pip
python -m pip install -r requirements.txt pyinstaller
if errorlevel 1 (
    echo.
    echo ERROR: pip install failed. Common causes: no internet connection,
    echo or a proxy/firewall blocking pip. See the error above for details.
    pause
    exit /b 1
)
echo.

echo Building mp3redactor.exe ...
python -m PyInstaller --noconfirm --onefile --windowed ^
    --name mp3redactor ^
    --icon assets\icon.ico ^
    --add-data "assets;assets" ^
    --add-data "README.md;." ^
    --add-data "CHANGELOG.md;." ^
    main.py
if errorlevel 1 (
    echo.
    echo ERROR: PyInstaller failed. See the error output above for details.
    pause
    exit /b 1
)
echo.

if not exist "dist\mp3redactor.exe" (
    echo.
    echo ERROR: PyInstaller reported success but dist\mp3redactor.exe
    echo was not found. Please copy the full output above and report it.
    pause
    exit /b 1
)

echo Copying external tool binaries ^(mp3val.exe, keyfinder-cli.exe^) alongside the exe...
if exist "tools\" (
    xcopy /E /I /Y tools dist\tools >nul
) else (
    echo   NOTE: no tools\ folder found -- skipping. File-integrity
    echo   checking/fixing and key detection will report TOOL MISSING
    echo   until mp3val.exe / keyfinder-cli.exe are placed in tools\
    echo   and this build is re-run. See README.md.
)
echo.

echo.
echo ================================================================
echo  SUCCESS. Your app is at: %cd%\dist\mp3redactor.exe
echo  That one file ^(plus the dist\tools folder alongside it, if
echo  present^) can be copied anywhere and run with no Python install
echo  needed.
echo ================================================================
pause
