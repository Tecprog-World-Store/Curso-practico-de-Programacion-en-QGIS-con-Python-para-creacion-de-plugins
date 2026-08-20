# Depuración y pruebas

## Fuera de QGIS
Ejecute:

```bat
python -m pytest -q
```

Esto comprueba estructura y sintaxis.

## Dentro de QGIS
Pruebe:
1. proyecto vacío;
2. una capa válida;
3. capa sin selección;
4. salida cancelada;
5. CRS geográfico;
6. geometrías vacías;
7. varias capas;
8. URL inválida;
9. descarga web sin conexión.

Observe el panel de mensajes y la consola Python.
