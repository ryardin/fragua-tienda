from decimal import Decimal

from precios import precio_unitario, redondear_centavos, total


def test_precio_unitario_sin_descuento():
    assert precio_unitario(100, 1) == 100


def test_precio_unitario_mayorista():
    assert precio_unitario(100, 20) == 90


def test_redondear_un_valor_exacto():
    assert redondear_centavos(Decimal("10.50")) == Decimal("10.50")


def test_total_de_un_pedido_vacio():
    assert total([]) == 0
