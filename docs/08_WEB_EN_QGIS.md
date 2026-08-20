# Acceso web desde QGIS

Para integrarse con la configuración de red/proxy de QGIS es preferible utilizar
`QgsNetworkAccessManager`.

El ejemplo del curso:
- acepta HTTP/HTTPS;
- envía un User-Agent identificable;
- analiza HTML estático;
- exporta enlaces.

No implementa bypass de autenticación, CAPTCHA ni scraping agresivo.
