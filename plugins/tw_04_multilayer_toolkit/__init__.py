def classFactory(iface):
    from .plugin import MultiLayerPlugin
    return MultiLayerPlugin(iface)
