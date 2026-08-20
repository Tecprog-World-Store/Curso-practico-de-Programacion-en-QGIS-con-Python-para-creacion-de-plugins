<div align="center">
  <img src="src/logo-tecprog-world.png" alt="Tecprog World E.I.R.L." width="240">

# Curso práctico de Programación en QGIS con Python para creación de plugins

**Tecprog World E.I.R.L. · TW Educa**

Automatización GIS con **PyQGIS**, Processing Framework, PyQt y plugins instalables.

</div>

> **Logo:** `src/logo-tecprog-world.png` está deliberadamente versionado y NO se
> encuentra en `.gitignore`. El archivo incluido es un marcador visual generado para
> que el README no quede roto; antes de publicar, reemplácelo por el logo corporativo
> real manteniendo exactamente el mismo nombre.

## 1. Entorno objetivo

El material fue organizado para **QGIS 3.34.15‑Prizren o versiones QGIS 3.x
posteriores**, con especial atención a Windows 11 de 64 bits. La estructura sigue
las convenciones de plugins Python de QGIS: `metadata.txt`, `__init__.py`,
`classFactory()`, clase principal, archivos `.ui` cuando corresponde y uso de
Processing/PyQt.

La captura siguiente corresponde al entorno de referencia proporcionado para el curso:

![QGIS 3.34.15 de referencia](docs/screenshots/qgis_3_34_15_entorno.png)

## 2. Qué aprenderás

- usar la consola Python de QGIS;
- acceder a proyectos, capas, atributos y geometrías;
- automatizar geoprocesos con PyQGIS y Processing;
- crear capas temporales y GeoPackage;
- construir GUI con PyQt y Qt Designer;
- manejar señales, slots, progreso y validaciones;
- trabajar con múltiples capas;
- consumir páginas web públicas desde un plugin;
- crear un Processing Provider;
- empaquetar e instalar plugins en Windows.

## 3. Plugins incluidos

| Plugin | Nivel | Conceptos |
|---|---|---|
| `tw_01_hola_qgis` | Inicial | QAction, toolbar, message bar |
| `tw_02_layer_inspector` | Inicial/intermedio | QgsProject, capas, campos, CRS, CSV |
| `tw_03_spatial_attributes` | Intermedio | geometrías, área/longitud, memoria, GeoPackage |
| `tw_04_multilayer_toolkit` | Intermedio/avanzado | selección múltiple, Processing, merge, reporte |
| `tw_05_processing_provider` | Avanzado | algoritmo propio en Processing Toolbox |
| `tw_06_web_catalog` | Avanzado | QNetworkAccessManager, HTML público, tabla/CSV |
| `tw_07_gis_workbench` | Proyecto final | `.ui`, buffer, exportación, reporte, barra de progreso |

Cada carpeta bajo `plugins/` puede copiarse directamente al directorio del perfil
de QGIS o instalarse desde su ZIP individual ubicado en `dist_plugins/`.

## 4. Ruta de plugins en Windows

Para el perfil `default`, QGIS normalmente usa:

```text
%APPDATA%\QGIS\QGIS3\profiles\default\python\plugins
```

En una instalación típica:

```text
C:\Users\TU_USUARIO\AppData\Roaming\QGIS\QGIS3\profiles\default\python\plugins
```

No escriba literalmente `ACER` en otros equipos: el instalador usa `%APPDATA%`.

## 5. Instalación rápida de todos los plugins

Abra PowerShell o CMD en la raíz del repositorio:

```bat
scripts\instalar_plugins_default.bat
```

El script copia las siete carpetas hacia el perfil `default`.

Después:

1. reinicie QGIS o utilice un plugin de recarga durante desarrollo;
2. vaya a **Complementos > Administrar e instalar complementos**;
3. active el plugin que desea probar.

## 6. Instalación manual de un plugin

Copie, por ejemplo:

```text
plugins\tw_01_hola_qgis
```

hacia:

```text
%APPDATA%\QGIS\QGIS3\profiles\default\python\plugins\tw_01_hola_qgis
```

La estructura final debe contener directamente:

```text
tw_01_hola_qgis\
    __init__.py
    metadata.txt
    plugin.py
    icon.svg
```

No añada una carpeta duplicada del tipo
`tw_01_hola_qgis\tw_01_hola_qgis\...`.

## 7. Instalación desde ZIP

En `dist_plugins/` se generan ZIP independientes. En QGIS use:

**Complementos > Administrar e instalar complementos > Instalar desde ZIP**

Ejemplo:

```text
dist_plugins\tw_07_gis_workbench.zip
```

## 8. Consola PyQGIS

El directorio `examples/console/` contiene scripts cortos para copiar en la consola
de QGIS y estudiar:

- proyecto actual;
- capas;
- campos;
- selección;
- geometrías;
- CRS;
- extensión;
- creación de capas en memoria.

## 9. Processing Framework

Los ejemplos utilizan algoritmos `native:` cuando es adecuado, por ejemplo:

```python
processing.run(
    "native:buffer",
    {
        "INPUT": layer,
        "DISTANCE": 100.0,
        "SEGMENTS": 8,
        "DISSOLVE": False,
        "OUTPUT": "memory:"
    }
)
```

El plugin `tw_05_processing_provider` registra además un algoritmo propio en la
Processing Toolbox.

## 10. GUI con Qt Designer

El proyecto final contiene:

```text
plugins/tw_07_gis_workbench/workbench_dialog.ui
```

que puede abrirse y modificarse con Qt Designer. El plugin lo carga mediante
`qgis.PyQt.uic.loadUiType`, evitando obligar al estudiante a compilar manualmente
el `.ui` durante las primeras prácticas.

## 11. Plugin web

`tw_06_web_catalog` descarga HTML de una URL pública proporcionada por el usuario y
extrae título, enlaces y textos básicos. Está diseñado para enseñanza de acceso web
desde QGIS, no para evadir autenticación, CAPTCHA, restricciones de acceso ni
términos de servicio.

## 12. Datos multicapas de práctica

Ejecute, desde la consola Python de QGIS:

```python
exec(open(r"RUTA\examples\scripts\crear_datos_demo_qgis.py", encoding="utf-8").read())
```

El script genera un GeoPackage con varias capas:

- `estaciones`;
- `tramos`;
- `subcuencas`.

De este modo el estudiante puede practicar plugins multicapas sin depender de datos
privados.

## 13. Proyecto final

El plugin `tw_07_gis_workbench` integra:

- selección de capa;
- selección de campo;
- buffer mediante Processing;
- exportación de selección;
- reporte del proyecto;
- mensajes y validaciones;
- progreso;
- carga de resultados al proyecto.

Vea `docs/10_PROYECTO_FINAL.md`.

## 14. Compatibilidad

El `metadata.txt` de los ejemplos declara:

```text
qgisMinimumVersion=3.34
```

y no fija un `qgisMaximumVersion`, de modo que no se bloquean arbitrariamente
versiones QGIS 3.x posteriores. Esto **no significa compatibilidad garantizada con
QGIS 4**: un cambio mayor de Qt/Python/QGIS API debe probarse explícitamente.

## 15. Pruebas

Fuera de QGIS se pueden ejecutar pruebas estáticas:

```bat
python -m pytest -q
```

Estas verifican estructura, metadatos, sintaxis Python y que el logo no esté
ignorado. Las pruebas funcionales de PyQGIS deben realizarse dentro de QGIS.

## 16. Documentación

Revise en orden:

1. `docs/00_RUTA_APRENDIZAJE.md`
2. `docs/01_ENTORNO_QGIS_WINDOWS.md`
3. `docs/02_CONSOLA_PYQGIS.md`
4. `docs/03_ESTRUCTURA_PLUGIN.md`
5. `docs/04_CAPAS_GEOMETRIA_CRS.md`
6. `docs/05_PROCESSING.md`
7. `docs/06_PYQT_QT_DESIGNER.md`
8. `docs/07_MULTICAPAS.md`
9. `docs/08_WEB_EN_QGIS.md`
10. `docs/09_DEPURACION_PRUEBAS.md`
11. `docs/10_PROYECTO_FINAL.md`
12. `docs/11_PUBLICACION_DISTRIBUCION.md`

---
**Tecprog World E.I.R.L. · TW Educa**
