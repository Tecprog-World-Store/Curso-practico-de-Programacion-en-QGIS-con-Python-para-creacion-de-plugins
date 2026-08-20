from pathlib import Path
from qgis.PyQt.QtWidgets import (
    QAction, QDialog, QVBoxLayout, QComboBox, QLabel, QPushButton,
    QFileDialog, QMessageBox, QCheckBox
)
from qgis.PyQt.QtGui import QIcon
from qgis.core import (
    QgsProject, QgsVectorLayer, QgsField, QgsVectorFileWriter,
    QgsCoordinateTransformContext, QgsWkbTypes, Qgis
)
from qgis.PyQt.QtCore import QVariant

class SpatialDialog(QDialog):
    def __init__(self, iface):
        super().__init__(iface.mainWindow())
        self.iface = iface
        self.setWindowTitle("TW Spatial Attributes")
        self.resize(520, 250)
        lay = QVBoxLayout(self)
        lay.addWidget(QLabel("Capa vectorial:"))
        self.layer_combo = QComboBox()
        lay.addWidget(self.layer_combo)
        self.copy_check = QCheckBox("Crear copia en memoria antes de modificar")
        self.copy_check.setChecked(True)
        lay.addWidget(self.copy_check)
        self.run_btn = QPushButton("Calcular atributos")
        self.export_btn = QPushButton("Exportar capa activa a GeoPackage")
        lay.addWidget(self.run_btn)
        lay.addWidget(self.export_btn)
        self.run_btn.clicked.connect(self.calculate)
        self.export_btn.clicked.connect(self.export_gpkg)
        self.refresh_layers()

    def refresh_layers(self):
        self.layer_combo.clear()
        for lyr in QgsProject.instance().mapLayers().values():
            if isinstance(lyr, QgsVectorLayer):
                self.layer_combo.addItem(lyr.name(), lyr.id())

    def layer(self):
        return QgsProject.instance().mapLayer(self.layer_combo.currentData())

    def calculate(self):
        layer = self.layer()
        if not layer:
            QMessageBox.warning(self, "TW Educa", "Seleccione una capa vectorial.")
            return

        if self.copy_check.isChecked():
            layer = layer.materialize(layer.getFeatures())
            layer.setName(layer.name() + "_metricas")
            QgsProject.instance().addMapLayer(layer)

        provider = layer.dataProvider()
        geom_type = QgsWkbTypes.geometryType(layer.wkbType())

        names = [f.name() for f in layer.fields()]
        new_fields = []
        if "tw_area" not in names:
            new_fields.append(QgsField("tw_area", QVariant.Double))
        if "tw_length" not in names:
            new_fields.append(QgsField("tw_length", QVariant.Double))
        if "tw_x" not in names:
            new_fields.append(QgsField("tw_x", QVariant.Double))
        if "tw_y" not in names:
            new_fields.append(QgsField("tw_y", QVariant.Double))

        if new_fields:
            provider.addAttributes(new_fields)
            layer.updateFields()

        idx_area = layer.fields().indexOf("tw_area")
        idx_len = layer.fields().indexOf("tw_length")
        idx_x = layer.fields().indexOf("tw_x")
        idx_y = layer.fields().indexOf("tw_y")

        changes = {}
        for ft in layer.getFeatures():
            g = ft.geometry()
            if not g or g.isEmpty():
                continue
            c = g.centroid().asPoint()
            changes[ft.id()] = {
                idx_area: g.area(),
                idx_len: g.length(),
                idx_x: c.x(),
                idx_y: c.y(),
            }

        provider.changeAttributeValues(changes)
        layer.updateExtents()
        layer.triggerRepaint()

        self.iface.messageBar().pushMessage(
            "TW Educa",
            f"Procesadas {len(changes)} geometrías. "
            "Área/longitud usan las unidades del CRS de la capa.",
            level=Qgis.Info,
            duration=7
        )

    def export_gpkg(self):
        layer = self.layer()
        if not layer:
            return
        path, _ = QFileDialog.getSaveFileName(
            self, "Guardar GeoPackage", "resultado_metricas.gpkg", "GeoPackage (*.gpkg)"
        )
        if not path:
            return
        options = QgsVectorFileWriter.SaveVectorOptions()
        options.driverName = "GPKG"
        options.layerName = layer.name()
        options.actionOnExistingFile = QgsVectorFileWriter.CreateOrOverwriteFile
        result, error_message = QgsVectorFileWriter.writeAsVectorFormatV3(
            layer, path, QgsCoordinateTransformContext(), options
        )
        if result != QgsVectorFileWriter.NoError:
            QMessageBox.critical(self, "TW Educa", error_message)
        else:
            QMessageBox.information(self, "TW Educa", f"Guardado:\n{path}")

class SpatialAttributesPlugin:
    def __init__(self, iface):
        self.iface = iface
        self.action = None
        self.dialog = None
        self.menu = "&TW Educa"

    def initGui(self):
        self.action = QAction(
            QIcon(str(Path(__file__).with_name("icon.svg"))),
            "TW 03 - Spatial Attributes", self.iface.mainWindow()
        )
        self.action.triggered.connect(self.run)
        self.iface.addPluginToMenu(self.menu, self.action)

    def unload(self):
        if self.action:
            self.iface.removePluginMenu(self.menu, self.action)
            self.action.deleteLater()

    def run(self):
        self.dialog = SpatialDialog(self.iface)
        self.dialog.exec()
