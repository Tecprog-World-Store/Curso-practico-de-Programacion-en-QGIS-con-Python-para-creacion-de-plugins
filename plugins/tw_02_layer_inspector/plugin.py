from pathlib import Path
import csv
from qgis.PyQt.QtWidgets import (
    QAction, QDialog, QVBoxLayout, QTableWidget, QTableWidgetItem,
    QPushButton, QHBoxLayout, QFileDialog, QMessageBox
)
from qgis.PyQt.QtGui import QIcon
from qgis.core import QgsProject, QgsVectorLayer

class InspectorDialog(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("TW Layer Inspector")
        self.resize(950, 480)
        layout = QVBoxLayout(self)
        self.table = QTableWidget(0, 8)
        self.table.setHorizontalHeaderLabels([
            "Nombre", "Tipo", "Proveedor", "CRS", "Features",
            "Seleccionadas", "Campos", "Extensión"
        ])
        layout.addWidget(self.table)
        row = QHBoxLayout()
        self.refresh_btn = QPushButton("Actualizar")
        self.export_btn = QPushButton("Exportar CSV")
        self.close_btn = QPushButton("Cerrar")
        row.addWidget(self.refresh_btn)
        row.addWidget(self.export_btn)
        row.addStretch()
        row.addWidget(self.close_btn)
        layout.addLayout(row)
        self.refresh_btn.clicked.connect(self.refresh)
        self.export_btn.clicked.connect(self.export_csv)
        self.close_btn.clicked.connect(self.accept)
        self.refresh()

    def records(self):
        result = []
        for layer in QgsProject.instance().mapLayers().values():
            is_vector = isinstance(layer, QgsVectorLayer)
            extent = layer.extent()
            result.append({
                "Nombre": layer.name(),
                "Tipo": "Vector" if is_vector else layer.type().name if hasattr(layer.type(), "name") else str(layer.type()),
                "Proveedor": layer.providerType(),
                "CRS": layer.crs().authid() or layer.crs().description(),
                "Features": layer.featureCount() if is_vector else "",
                "Seleccionadas": layer.selectedFeatureCount() if is_vector else "",
                "Campos": ", ".join(f.name() for f in layer.fields()) if is_vector else "",
                "Extensión": f"{extent.xMinimum():.4f}, {extent.yMinimum():.4f}, {extent.xMaximum():.4f}, {extent.yMaximum():.4f}",
            })
        return result

    def refresh(self):
        records = self.records()
        self.table.setRowCount(len(records))
        for r, rec in enumerate(records):
            for c, key in enumerate(rec.keys()):
                self.table.setItem(r, c, QTableWidgetItem(str(rec[key])))
        self.table.resizeColumnsToContents()

    def export_csv(self):
        path, _ = QFileDialog.getSaveFileName(
            self, "Guardar inventario", "inventario_capas.csv", "CSV (*.csv)"
        )
        if not path:
            return
        records = self.records()
        if not records:
            QMessageBox.warning(self, "TW Educa", "No existen capas en el proyecto.")
            return
        with open(path, "w", newline="", encoding="utf-8-sig") as f:
            writer = csv.DictWriter(f, fieldnames=list(records[0].keys()))
            writer.writeheader()
            writer.writerows(records)
        QMessageBox.information(self, "TW Educa", f"Reporte guardado:\n{path}")

class LayerInspectorPlugin:
    def __init__(self, iface):
        self.iface = iface
        self.action = None
        self.dialog = None
        self.menu = "&TW Educa"

    def initGui(self):
        self.action = QAction(
            QIcon(str(Path(__file__).with_name("icon.svg"))),
            "TW 02 - Layer Inspector", self.iface.mainWindow()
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
        self.dialog = InspectorDialog(self.iface.mainWindow())
        self.dialog.exec()
