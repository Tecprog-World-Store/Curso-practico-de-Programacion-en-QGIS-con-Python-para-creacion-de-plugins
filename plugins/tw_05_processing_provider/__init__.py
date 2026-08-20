def classFactory(iface):
    from .plugin import ProcessingProviderPlugin
    return ProcessingProviderPlugin(iface)
