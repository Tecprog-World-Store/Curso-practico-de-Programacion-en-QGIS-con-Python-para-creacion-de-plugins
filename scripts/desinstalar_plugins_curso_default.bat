@echo off
setlocal
set "DEST=%APPDATA%\QGIS\QGIS3\profiles\default\python\plugins"
for %%P in (
tw_01_hola_qgis
tw_02_layer_inspector
tw_03_spatial_attributes
tw_04_multilayer_toolkit
tw_05_processing_provider
tw_06_web_catalog
tw_07_gis_workbench
) do (
  if exist "%DEST%\%%P" (
    echo Eliminando %%P...
    rmdir /S /Q "%DEST%\%%P"
  )
)
echo Finalizado.
endlocal
pause
