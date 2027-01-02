@echo off
cd /d "%~dp0"
set "B="
for /d %%D in ("%ProgramFiles%\Blender Foundation\Blender*") do if exist "%%D\blender.exe" set "B=%%D\blender.exe"
if not defined B (
  echo Blender topilmadi. blender.org dan o'rnating.
  pause
  exit /b
)
echo %B%
"%B%" -b film.blend -P gpu.py -- test
pause
