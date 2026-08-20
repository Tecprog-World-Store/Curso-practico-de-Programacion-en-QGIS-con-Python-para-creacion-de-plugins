def classFactory(iface):
    from .plugin import LayerInspectorPlugin
    return LayerInspectorPlugin(iface)
