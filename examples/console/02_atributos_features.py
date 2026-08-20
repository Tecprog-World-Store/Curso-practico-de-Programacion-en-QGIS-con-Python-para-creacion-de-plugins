layer = iface.activeLayer()
if layer is None:
    raise RuntimeError("Active una capa vectorial.")

print("Campos:", [f.name() for f in layer.fields()])
for i, feature in enumerate(layer.getFeatures()):
    print(feature.id(), feature.attributes())
    if i >= 9:
        break
