import processing
from qgis.core import QgsProject

layer = iface.activeLayer()
result = processing.run("native:buffer", {
    "INPUT": layer,
    "DISTANCE": 100,
    "SEGMENTS": 8,
    "DISSOLVE": False,
    "OUTPUT": "memory:"
})
QgsProject.instance().addMapLayer(result["OUTPUT"])
