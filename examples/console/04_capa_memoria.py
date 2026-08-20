from qgis.core import QgsVectorLayer, QgsProject, QgsFeature, QgsGeometry, QgsPointXY

mem = QgsVectorLayer("Point?crs=EPSG:4326", "puntos_demo", "memory")
provider = mem.dataProvider()
features = []
for i in range(5):
    f = QgsFeature()
    f.setGeometry(QgsGeometry.fromPointXY(QgsPointXY(-77.05 + i*0.01, -12.05)))
    features.append(f)
provider.addFeatures(features)
QgsProject.instance().addMapLayer(mem)
