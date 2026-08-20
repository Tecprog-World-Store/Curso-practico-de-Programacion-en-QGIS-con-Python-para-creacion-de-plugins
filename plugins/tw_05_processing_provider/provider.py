from qgis.core import QgsProcessingProvider
from .algorithm import GeometryMetricsAlgorithm

class TwProvider(QgsProcessingProvider):
    def id(self):
        return "tweduca"

    def name(self):
        return "TW Educa"

    def longName(self):
        return "TW Educa - Algoritmos didácticos"

    def loadAlgorithms(self):
        self.addAlgorithm(GeometryMetricsAlgorithm())
