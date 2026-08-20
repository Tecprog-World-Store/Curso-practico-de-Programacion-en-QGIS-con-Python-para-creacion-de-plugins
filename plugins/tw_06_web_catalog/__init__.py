def classFactory(iface):
    from .plugin import WebCatalogPlugin
    return WebCatalogPlugin(iface)
