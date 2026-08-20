from qgis.PyQt.QtWidgets import QAction, QMessageBox
from qgis.PyQt.QtGui import QIcon
from pathlib import Path

class HolaQgisPlugin:
    def __init__(self, iface):
        self.iface = iface
        self.action = None
        self.menu = "&TW Educa"

    def initGui(self):
        icon = QIcon(str(Path(__file__).with_name("icon.svg")))
        self.action = QAction(icon, "Hola QGIS", self.iface.mainWindow())
        self.action.setToolTip("Ejemplo mínimo de plugin PyQGIS")
        self.action.triggered.connect(self.run)
        self.iface.addPluginToMenu(self.menu, self.action)
        self.iface.addToolBarIcon(self.action)

    def unload(self):
        if self.action:
            self.iface.removePluginMenu(self.menu, self.action)
            self.iface.removeToolBarIcon(self.action)
            self.action.deleteLater()
            self.action = None

    def run(self):
        project = self.iface.project()
        n_layers = len(project.mapLayers())
        self.iface.messageBar().pushSuccess(
            "TW Educa",
            f"Plugin activo. El proyecto contiene {n_layers} capa(s)."
        )
        QMessageBox.information(
            self.iface.mainWindow(),
            "TW 01 - Hola QGIS",
            "Primer plugin cargado correctamente.\n\n"
            "Conceptos: QAction, toolbar, menú, QgsProject y messageBar()."
        )
