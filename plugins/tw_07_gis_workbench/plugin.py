from pathlib import Path
import csv
import processing
from qgis.PyQt import uic
from qgis.PyQt.QtWidgets import QAction, QFileDialog, QMessageBox
from qgis.PyQt.QtGui import QIcon
from qgis.core import (
    QgsProject, QgsVectorLayer, QgsVectorFileWriter,
    QgsCoordinateTransformContext
)

FORM_CLASS, _ = uic.loadUiType(str(Path(__file__).with_name("workbench_dialog.ui")))

class WorkbenchDialog(FORM_CLASS):
    pass

class GisWorkbenchPlugin:
    def __init__(self, iface):
        self.iface = iface
        self.action = None
        self.dialog = None
        self.menu = "&TW Educa"

    def initGui(self):
        self.action = QAction(
            QIcon(str(Path(__file__).with_name("icon.svg"))),
            "TW 07 - GIS Workbench", self.iface.mainWindow()
        )
        self.action.triggered.connect(self.run)
        self.iface.addPluginToMenu(self.menu, self.action)
        self.iface.addToolBarIcon(self.action)

    def unload(self):
        if self.action:
            self.iface.removePluginMenu(self.menu, self.action)
            self.iface.removeToolBarIcon(self.action)
            self.action.deleteLater()

    def run(self):
        self.dialog = WorkbenchDialog(self.iface.mainWindow())
        self.dialog.refreshButton.clicked.connect(self.refresh_layers)
        self.dialog.layerCombo.currentIndexChanged.connect(self.refresh_fields)
        self.dialog.bufferButton.clicked.connect(self.create_buffer)
        self.dialog.exportButton.clicked.connect(self.export_selection)
        self.dialog.reportButton.clicked.connect(self.report_project)
        self.dialog.buttonBox.rejected.connect(self.dialog.reject)
        self.refresh_layers()
        self.log("Workbench iniciado.")
        self.dialog.exec()

    def log(self, text):
        self.dialog.logEdit.appendPlainText(text)

    def refresh_layers(self):
        self.dialog.layerCombo.clear()
        for layer in QgsProject.instance().mapLayers().values():
            if isinstance(layer, QgsVectorLayer):
                self.dialog.layerCombo.addItem(layer.name(), layer.id())
        self.refresh_fields()
        self.log("Lista de capas actualizada.")

    def layer(self):
        return QgsProject.instance().mapLayer(self.dialog.layerCombo.currentData())

    def refresh_fields(self):
        self.dialog.fieldCombo.clear()
        layer = self.layer()
        if layer:
            self.dialog.fieldCombo.addItems([f.name() for f in layer.fields()])

    def create_buffer(self):
        layer = self.layer()
        if not layer:
            QMessageBox.warning(self.dialog, "TW Educa", "No hay capa vectorial.")
            return
        distance = self.dialog.distanceSpin.value()
        self.dialog.progressBar.setValue(10)
        self.log(f"Buffer: capa={layer.name()}, distancia={distance}")
        result = processing.run(
            "native:buffer",
            {
                "INPUT": layer,
                "DISTANCE": distance,
                "SEGMENTS": 8,
                "END_CAP_STYLE": 0,
                "JOIN_STYLE": 0,
                "MITER_LIMIT": 2,
                "DISSOLVE": False,
                "OUTPUT": "memory:"
            }
        )
        self.dialog.progressBar.setValue(80)
        out = result["OUTPUT"]
        out.setName(layer.name() + "_buffer")
        QgsProject.instance().addMapLayer(out)
        self.dialog.progressBar.setValue(100)
        self.log(f"Buffer creado: {out.featureCount()} features.")

    def export_selection(self):
        layer = self.layer()
        if not layer:
            return
        if layer.selectedFeatureCount() == 0:
            QMessageBox.warning(
                self.dialog, "TW Educa",
                "Seleccione al menos una entidad en el mapa."
            )
            return
        path, _ = QFileDialog.getSaveFileName(
            self.dialog, "Guardar selección", "seleccion.gpkg", "GeoPackage (*.gpkg)"
        )
        if not path:
            return
        selected = layer.materialize(layer.getSelectedFeatures())
        options = QgsVectorFileWriter.SaveVectorOptions()
        options.driverName = "GPKG"
        options.layerName = "seleccion"
        options.actionOnExistingFile = QgsVectorFileWriter.CreateOrOverwriteFile
        result, msg = QgsVectorFileWriter.writeAsVectorFormatV3(
            selected, path, QgsCoordinateTransformContext(), options
        )
        if result == QgsVectorFileWriter.NoError:
            self.log(f"Selección exportada: {path}")
        else:
            QMessageBox.critical(self.dialog, "TW Educa", msg)

    def report_project(self):
        path, _ = QFileDialog.getSaveFileName(
            self.dialog, "Reporte", "reporte_proyecto.csv", "CSV (*.csv)"
        )
        if not path:
            return
        layers = list(QgsProject.instance().mapLayers().values())
        with open(path, "w", newline="", encoding="utf-8-sig") as f:
            w = csv.writer(f)
            w.writerow(["nombre", "provider", "crs", "features"])
            for lyr in layers:
                w.writerow([
                    lyr.name(),
                    lyr.providerType(),
                    lyr.crs().authid(),
                    lyr.featureCount() if hasattr(lyr, "featureCount") else ""
                ])
        self.log(f"Reporte guardado: {path}")
