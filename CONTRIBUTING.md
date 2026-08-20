# Contribuciones

- Mantenga `qgisMinimumVersion=3.34` salvo una decisión documentada.
- No importe PyQt5 directamente; use `qgis.PyQt` para respetar el entorno QGIS.
- Todo plugin debe implementar `classFactory()`.
- Toda acción registrada debe eliminarse correctamente en `unload()`.
- Valide entradas, CRS, geometrías y rutas de salida.
- Prefiera algoritmos `native:` y APIs PyQGIS públicas.
- No bloquee la interfaz con tareas extensas; use `QgsTask` cuando sea necesario.
- No incluya credenciales, tokens ni rutas personales.
