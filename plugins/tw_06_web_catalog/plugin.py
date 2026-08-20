from pathlib import Path
import csv
from html.parser import HTMLParser
from urllib.parse import urljoin
from qgis.PyQt.QtWidgets import (
    QAction, QDialog, QVBoxLayout, QLineEdit, QPushButton, QTableWidget,
    QTableWidgetItem, QFileDialog, QMessageBox, QLabel
)
from qgis.PyQt.QtGui import QIcon
from qgis.PyQt.QtCore import QUrl
from qgis.PyQt.QtNetwork import QNetworkRequest
from qgis.core import QgsNetworkAccessManager

class LinkParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = []
        self.title = ""
        self._in_title = False
        self._anchor = None

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag.lower() == "title":
            self._in_title = True
        if tag.lower() == "a" and attrs.get("href"):
            self._anchor = {"href": attrs["href"], "text": ""}

    def handle_data(self, data):
        if self._in_title:
            self.title += data.strip()
        if self._anchor is not None:
            self._anchor["text"] += data.strip()

    def handle_endtag(self, tag):
        if tag.lower() == "title":
            self._in_title = False
        if tag.lower() == "a" and self._anchor is not None:
            self.links.append(self._anchor)
            self._anchor = None

class WebDialog(QDialog):
    def __init__(self, iface):
        super().__init__(iface.mainWindow())
        self.iface = iface
        self.manager = QgsNetworkAccessManager.instance()
        self.reply = None
        self.rows = []
        self.setWindowTitle("TW Web Catalog")
        self.resize(900, 520)
        lay = QVBoxLayout(self)
        lay.addWidget(QLabel(
            "URL pública. No use esta herramienta para evadir autenticación, CAPTCHA o restricciones."
        ))
        self.url = QLineEdit("https://www.qgis.org/")
        lay.addWidget(self.url)
        self.fetch = QPushButton("Obtener HTML y extraer enlaces")
        self.export = QPushButton("Exportar enlaces a CSV")
        self.export.setEnabled(False)
        lay.addWidget(self.fetch)
        lay.addWidget(self.export)
        self.table = QTableWidget(0, 2)
        self.table.setHorizontalHeaderLabels(["Texto", "URL"])
        lay.addWidget(self.table)
        self.status = QLabel("Listo")
        lay.addWidget(self.status)
        self.fetch.clicked.connect(self.start_request)
        self.export.clicked.connect(self.export_csv)

    def start_request(self):
        url = QUrl(self.url.text().strip())
        if not url.isValid() or url.scheme() not in ("http", "https"):
            QMessageBox.warning(self, "TW Educa", "Ingrese una URL http/https válida.")
            return
        self.status.setText("Descargando...")
        self.fetch.setEnabled(False)
        request = QNetworkRequest(url)
        request.setRawHeader(b"User-Agent", b"TW-Educa-QGIS-Teaching-Plugin/0.1")
        self.reply = self.manager.get(request)
        self.reply.finished.connect(self.finish_request)

    def finish_request(self):
        self.fetch.setEnabled(True)
        if self.reply.error():
            QMessageBox.critical(self, "TW Educa", self.reply.errorString())
            self.status.setText("Error")
            self.reply.deleteLater()
            return
        data = bytes(self.reply.readAll()).decode("utf-8", errors="replace")
        base = self.reply.url().toString()
        parser = LinkParser()
        parser.feed(data)
        self.rows = [
            (item["text"][:250], urljoin(base, item["href"]))
            for item in parser.links
        ]
        self.table.setRowCount(len(self.rows))
        for r, (text, url) in enumerate(self.rows):
            self.table.setItem(r, 0, QTableWidgetItem(text))
            self.table.setItem(r, 1, QTableWidgetItem(url))
        self.table.resizeColumnsToContents()
        self.export.setEnabled(bool(self.rows))
        self.status.setText(f"Título: {parser.title or '(sin título)'} | Enlaces: {len(self.rows)}")
        self.reply.deleteLater()

    def export_csv(self):
        path, _ = QFileDialog.getSaveFileName(
            self, "Guardar", "enlaces_web.csv", "CSV (*.csv)"
        )
        if not path:
            return
        with open(path, "w", newline="", encoding="utf-8-sig") as f:
            w = csv.writer(f)
            w.writerow(["texto", "url"])
            w.writerows(self.rows)
        QMessageBox.information(self, "TW Educa", f"Guardado:\n{path}")

class WebCatalogPlugin:
    def __init__(self, iface):
        self.iface = iface
        self.action = None
        self.menu = "&TW Educa"

    def initGui(self):
        self.action = QAction(
            QIcon(str(Path(__file__).with_name("icon.svg"))),
            "TW 06 - Web Catalog", self.iface.mainWindow()
        )
        self.action.triggered.connect(self.run)
        self.iface.addPluginToMenu(self.menu, self.action)

    def unload(self):
        if self.action:
            self.iface.removePluginMenu(self.menu, self.action)
            self.action.deleteLater()

    def run(self):
        WebDialog(self.iface).exec()
