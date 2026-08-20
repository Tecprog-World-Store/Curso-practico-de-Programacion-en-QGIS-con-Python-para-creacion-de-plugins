@echo off
setlocal
set "SOURCE=%~dp0..\plugins"
set "DEST=%APPDATA%\QGIS\QGIS3\profiles\default\python\plugins"

echo ==========================================================
echo TW Educa - Instalador de plugins para QGIS perfil default
echo ==========================================================
echo Origen:  %SOURCE%
echo Destino: %DEST%
echo.

if not exist "%DEST%" mkdir "%DEST%"

for /D %%P in ("%SOURCE%\tw_*") do (
  echo Copiando %%~nxP...
  if exist "%DEST%\%%~nxP" rmdir /S /Q "%DEST%\%%~nxP"
  xcopy "%%P" "%DEST%\%%~nxP\" /E /I /Y >nul
)

echo.
echo Instalacion terminada.
echo Reinicie QGIS y active los complementos desde el Administrador.
endlocal
pause
