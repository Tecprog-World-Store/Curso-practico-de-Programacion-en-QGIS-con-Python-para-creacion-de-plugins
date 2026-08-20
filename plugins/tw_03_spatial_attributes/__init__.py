def classFactory(iface):
    from .plugin import SpatialAttributesPlugin
    return SpatialAttributesPlugin(iface)
