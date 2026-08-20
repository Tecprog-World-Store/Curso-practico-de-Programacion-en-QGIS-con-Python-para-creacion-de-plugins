# Entorno QGIS en Windows

Entorno objetivo de referencia: QGIS 3.34.15 o QGIS 3.x posterior sobre Windows 11
de 64 bits.

Ruta habitual del perfil default:

`%APPDATA%\QGIS\QGIS3\profiles\default\python\plugins`

No instale con `pip` una segunda copia de PyQt para los plugins. Use los módulos
provistos por `qgis.PyQt`.

La consola Python integrada en QGIS ya ejecuta dentro del entorno PyQGIS.
