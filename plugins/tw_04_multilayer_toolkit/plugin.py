from pathlib import Path
import csv
import processing
from qgis.PyQt.QtWidgets import (
    QAction, QDialog, QVBoxLayout, QListWidget, QListWidgetItem,
    QAbstractItemView, QPushButton, QFileDialog, QMessageBox, QHBoxLayout
)
from qgis.PyQt.QtGui import QIcon
from qgis.core import QgsProject, QgsVectorLayer

class MultiLayerDialog(QDialog):
    def __init__(self, iface):
        super().__init__(iface.mainWindow())
        self.iface = iface
        self.setWindowTitle("TW MultiLayer Toolkit")
        self.resize(620, 480)
        lay = QVBoxLayout(self)
        self.list = QListWidget()
        self.list.setSelectionMode(QAbstractItemView.MultiSelection)
        lay.addWidget(self.list)
        row = QHBoxLayout()
        self.report_btn = QPushButton("Reporte CSV")
        self.merge_btn = QPushButton("Fusionar capas")
        self.refresh_btn = QPushButton("Actualizar")
        row.addWidget(self.report_btn)
        row.addWidget(self.merge_btn)
        row.addWidget(self.refresh_btn)
        lay.addLayout(row)
        self.report_btn.clicked.connect(self.report)
        self.merge_btn.clicked.connect(self.merge)
        self.refresh_btn.clicked.connect(self.refresh)
        self.refresh()

    def refresh(self):
        self.list.clear()
        for layer in QgsProject.instance().mapLayers().values():
            if isinstance(layer, QgsVectorLayer):
                item = QListWidgetItem(
                    f"{layer.name()} | {layer.crs().authid()} | {layer.featureCount()} features"
                )
                item.setData(256, layer.id())
                self.list.addItem(item)

    def selected_layers(self):
        result = []
        for item in self.list.selectedItems():
            layer = QgsProject.instance().mapLayer(item.data(256))
            if layer:
                result.append(layer)
        return result

    def report(self):
        layers = self.selected_layers()
        if not layers:
            QMessageBox.warning(self, "TW Educa", "Seleccione una o más capas.")
            return
        path, _ = QFileDialog.getSaveFileName(
            self, "Guardar reporte", "reporte_multicapas.csv", "CSV (*.csv)"
        )
        if not path:
            return
        with open(path, "w", newline="", encoding="utf-8-sig") as f:
            w = csv.writer(f)
            w.writerow(["capa", "crs", "features", "campos", "geometria"])
            for lyr in layers:
                w.writerow([
                    lyr.name(), lyr.crs().authid(), lyr.featureCount(),
                    "|".join(field.name() for field in lyr.fields()),
                    lyr.wkbType()
                ])
        QMessageBox.information(self, "TW Educa", f"Reporte:\n{path}")

    def merge(self):
        layers = self.selected_layers()
        if len(layers) < 2:
            QMessageBox.warning(self, "TW Educa", "Seleccione al menos dos capas.")
            return
        geom_types = {lyr.geometryType() for lyr in layers}
        if len(geom_types) != 1:
            QMessageBox.warning(
                self, "TW Educa",
                "Para esta práctica, las capas a fusionar deben compartir tipo geométrico."
            )
            return
        output, _ = QFileDialog.getSaveFileName(
            self, "Salida", "capas_fusionadas.gpkg", "GeoPackage (*.gpkg)"
        )
        if not output:
            return
        result = processing.run(
            "native:mergevectorlayers",
            {
                "LAYERS": layers,
                "CRS": layers[0].crs(),
                "OUTPUT": output
            }
        )
        out_layer = QgsVectorLayer(result["OUTPUT"], "TW_capas_fusionadas", "ogr")
        if out_layer.isValid():
            QgsProject.instance().addMapLayer(out_layer)
        QMessageBox.information(self, "TW Educa", "Proceso de fusión finalizado.")

class MultiLayerPlugin:
    def __init__(self, iface):
        self.iface = iface
        self.action = None
        self.menu = "&TW Educa"

    def initGui(self):
        self.action = QAction(
            QIcon(str(Path(__file__).with_name("icon.svg"))),
            "TW 04 - MultiLayer Toolkit", self.iface.mainWindow()
        )
        self.action.triggered.connect(self.run)
        self.iface.addPluginToMenu(self.menu, self.action)

    def unload(self):
        if self.action:
            self.iface.removePluginMenu(self.menu, self.action)
            self.action.deleteLater()

    def run(self):
        MultiLayerDialog(self.iface).exec()
