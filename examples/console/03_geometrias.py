from qgis.core import QgsWkbTypes
layer = iface.activeLayer()
for ft in layer.getFeatures():
    g = ft.geometry()
    print(ft.id(), QgsWkbTypes.displayString(g.wkbType()),
          "area=", g.area(), "length=", g.length())
