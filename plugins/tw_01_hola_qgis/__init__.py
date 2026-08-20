def classFactory(iface):
    from .plugin import HolaQgisPlugin
    return HolaQgisPlugin(iface)
