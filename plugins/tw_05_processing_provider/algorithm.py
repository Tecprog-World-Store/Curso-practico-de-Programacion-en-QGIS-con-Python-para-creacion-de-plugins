from qgis.PyQt.QtCore import QCoreApplication, QVariant
from qgis.core import (
    QgsProcessing, QgsProcessingAlgorithm, QgsProcessingParameterFeatureSource,
    QgsProcessingParameterFeatureSink, QgsFeatureSink, QgsFields, QgsField,
    QgsFeature, QgsWkbTypes
)

class GeometryMetricsAlgorithm(QgsProcessingAlgorithm):
    INPUT = "INPUT"
    OUTPUT = "OUTPUT"

    def tr(self, text):
        return QCoreApplication.translate("GeometryMetricsAlgorithm", text)

    def createInstance(self):
        return GeometryMetricsAlgorithm()

    def name(self):
        return "geometry_metrics"

    def displayName(self):
        return self.tr("Agregar métricas geométricas TW")

    def group(self):
        return self.tr("Geometría")

    def groupId(self):
        return "geometry"

    def shortHelpString(self):
        return self.tr(
            "Añade tw_x, tw_y, tw_area y tw_length. "
            "Las unidades dependen del CRS de entrada."
        )

    def initAlgorithm(self, config=None):
        self.addParameter(QgsProcessingParameterFeatureSource(
            self.INPUT, self.tr("Capa vectorial"), [QgsProcessing.TypeVectorAnyGeometry]
        ))
        self.addParameter(QgsProcessingParameterFeatureSink(
            self.OUTPUT, self.tr("Salida con métricas")
        ))

    def processAlgorithm(self, parameters, context, feedback):
        source = self.parameterAsSource(parameters, self.INPUT, context)
        if source is None:
            raise ValueError("No se pudo abrir la capa de entrada.")

        fields = QgsFields(source.fields())
        fields.append(QgsField("tw_x", QVariant.Double))
        fields.append(QgsField("tw_y", QVariant.Double))
        fields.append(QgsField("tw_area", QVariant.Double))
        fields.append(QgsField("tw_length", QVariant.Double))

        sink, dest_id = self.parameterAsSink(
            parameters, self.OUTPUT, context,
            fields, source.wkbType(), source.sourceCrs()
        )

        total = source.featureCount()
        for i, ft in enumerate(source.getFeatures()):
            if feedback.isCanceled():
                break
            out = QgsFeature(fields)
            out.setGeometry(ft.geometry())
            attrs = list(ft.attributes())
            g = ft.geometry()
            if g and not g.isEmpty():
                c = g.centroid().asPoint()
                attrs.extend([c.x(), c.y(), g.area(), g.length()])
            else:
                attrs.extend([None, None, None, None])
            out.setAttributes(attrs)
            sink.addFeature(out, QgsFeatureSink.FastInsert)
            if total:
                feedback.setProgress(int(100 * (i + 1) / total))

        return {self.OUTPUT: dest_id}
