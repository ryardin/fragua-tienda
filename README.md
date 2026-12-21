# fragua-tienda

Una tienda chiquita en Python, con errores puestos a propósito, para probar [Fragua](https://github.com/ryardin/fragua) sin arriesgar código propio.

Cada error está contado en un [issue](https://github.com/ryardin/fragua-tienda/issues). Los tests del repo pasan, pero no cubren esos errores: como en cualquier proyecto real, hay fallas que nadie detectó todavía.

## Qué hay

| Archivo | Qué hace |
| :--- | :--- |
| `precios.py` | Descuentos, IVA, redondeo y precio mayorista |
| `stock.py` | Existencias, reposición y faltantes |
| `pedidos.py` | Paginado, vencimiento y cancelación |
| `textos.py` | Formato de montos, mails, tarjetas y URLs |
| `tests/` | Tests con pytest |

## Probar Fragua con este repo

No hace falta hacer un fork: Fragua solo lee el repo. Después de instalar Fragua:

```sh
fragua connect ryardin/fragua-tienda
fragua try ryardin/fragua-tienda#1
```

Fragua propone el cambio y lo prueba en un contenedor aislado. No modifica nada en GitHub: la propuesta queda en tu máquina. Para aplicarla, hacé un fork y usá el `git apply` que te indica.

## Correr los tests

```sh
python -m pip install pytest
python -m pytest
```

## Licencia

Apache 2.0.
