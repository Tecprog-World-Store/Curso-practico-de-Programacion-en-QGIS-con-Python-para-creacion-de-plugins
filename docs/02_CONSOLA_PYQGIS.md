# Consola PyQGIS

Conceptos esenciales:

```python
from qgis.core import QgsProject
project = QgsProject.instance()
layers = project.mapLayers().values()
```

La variable `iface` es proporcionada por QGIS en la consola y representa la
interfaz principal.

Practique primero consultas sin modificar datos y luego cree capas en memoria.
