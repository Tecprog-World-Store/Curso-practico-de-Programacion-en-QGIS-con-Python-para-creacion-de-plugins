# Capas, geometría y CRS

No confunda coordenadas con distancias físicas. `geometry.area()` y
`geometry.length()` trabajan en el sistema de coordenadas de la geometría; si la
capa está en grados, el resultado no debe interpretarse directamente como m² o m.

Para mediciones geodésicas o reproyecciones, utilice clases específicas como
`QgsDistanceArea` y transformaciones de CRS cuando corresponda.
