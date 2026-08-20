def classFactory(iface):
    from .plugin import GisWorkbenchPlugin
    return GisWorkbenchPlugin(iface)
