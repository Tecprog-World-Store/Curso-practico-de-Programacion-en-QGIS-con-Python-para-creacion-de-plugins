from pathlib import Path
from qgis.core import (
    QgsVectorLayer, QgsField, QgsFeature, QgsGeometry, QgsPointXY,
    QgsProject, QgsVectorFileWriter, QgsCoordinateTransformContext
)
from qgis.PyQt.QtCore import QVariant

base = Path.home() / "Documents" / "TW_Educa_QGIS_Demo"
base.mkdir(parents=True, exist_ok=True)
gpkg = str(base / "datos_curso.gpkg")

def save(layer, layer_name, overwrite_file=False):
    options = QgsVectorFileWriter.SaveVectorOptions()
    options.driverName = "GPKG"
    options.layerName = layer_name
    options.actionOnExistingFile = (
        QgsVectorFileWriter.CreateOrOverwriteFile
        if overwrite_file
        else QgsVectorFileWriter.CreateOrOverwriteLayer
    )
    result, msg = QgsVectorFileWriter.writeAsVectorFormatV3(
        layer, gpkg, QgsCoordinateTransformContext(), options
    )
    if result != QgsVectorFileWriter.NoError:
        raise RuntimeError(msg)

# Estaciones
stations = QgsVectorLayer("Point?crs=EPSG:4326", "estaciones", "memory")
pr = stations.dataProvider()
pr.addAttributes([QgsField("codigo", QVariant.String), QgsField("valor", QVariant.Double)])
stations.updateFields()
for k, (lon, lat, value) in enumerate([
    (-77.06,-12.06,10.2), (-77.04,-12.05,13.5), (-77.02,-12.07,9.8),
    (-77.00,-12.04,15.1), (-76.98,-12.06,11.7)
], 1):
    f=QgsFeature(stations.fields())
    f.setAttributes([f"E{k:02d}", value])
    f.setGeometry(QgsGeometry.fromPointXY(QgsPointXY(lon,lat)))
    pr.addFeature(f)
save(stations, "estaciones", overwrite_file=True)

# Tramos
lines = QgsVectorLayer("LineString?crs=EPSG:4326", "tramos", "memory")
pr = lines.dataProvider()
pr.addAttributes([QgsField("id_tramo", QVariant.Int)])
lines.updateFields()
for k in range(4):
    f=QgsFeature(lines.fields())
    f["id_tramo"]=k+1
    f.setGeometry(QgsGeometry.fromPolylineXY([
        QgsPointXY(-77.07+k*0.02,-12.08),
        QgsPointXY(-77.05+k*0.02,-12.03)
    ]))
    pr.addFeature(f)
save(lines, "tramos")

# Polígonos
polys = QgsVectorLayer("Polygon?crs=EPSG:4326", "subcuencas", "memory")
pr = polys.dataProvider()
pr.addAttributes([QgsField("nombre", QVariant.String)])
polys.updateFields()
for k in range(3):
    x=-77.08+k*0.035
    ring=[
        QgsPointXY(x,-12.09), QgsPointXY(x+0.03,-12.09),
        QgsPointXY(x+0.03,-12.02), QgsPointXY(x,-12.02),
        QgsPointXY(x,-12.09)
    ]
    f=QgsFeature(polys.fields())
    f["nombre"]=f"SC_{k+1}"
    f.setGeometry(QgsGeometry.fromPolygonXY([ring]))
    pr.addFeature(f)
save(polys, "subcuencas")

for name in ["estaciones","tramos","subcuencas"]:
    layer=QgsVectorLayer(f"{gpkg}|layername={name}", name, "ogr")
    QgsProject.instance().addMapLayer(layer)

print("GeoPackage generado:", gpkg)
