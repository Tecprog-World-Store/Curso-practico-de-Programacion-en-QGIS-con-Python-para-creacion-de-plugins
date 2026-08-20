from qgis.core import QgsProject

project = QgsProject.instance()
print("Proyecto:", project.fileName() or "(sin guardar)")
for layer in project.mapLayers().values():
    print(layer.name(), layer.id(), layer.crs().authid(), layer.providerType())
