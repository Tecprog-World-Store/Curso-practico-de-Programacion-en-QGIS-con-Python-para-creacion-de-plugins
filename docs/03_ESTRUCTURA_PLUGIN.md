# Estructura mínima de un plugin

```text
mi_plugin/
    __init__.py
    metadata.txt
    plugin.py
```

`__init__.py` debe exponer `classFactory(iface)`. `metadata.txt` contiene nombre,
versión, versión mínima de QGIS y otros metadatos. La clase principal registra
acciones en `initGui()` y las retira en `unload()`.

Los ZIP de instalación deben contener una carpeta raíz propia del plugin.
