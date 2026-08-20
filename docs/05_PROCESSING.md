# Processing Framework

Processing permite reutilizar algoritmos de QGIS de forma reproducible.

```python
import processing
result = processing.run("native:buffer", {...})
```

Un plugin puede además registrar su propio `QgsProcessingProvider`. El ejemplo
`tw_05_processing_provider` muestra el ciclo de registro y eliminación del provider.
