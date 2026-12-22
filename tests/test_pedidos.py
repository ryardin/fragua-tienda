from datetime import date

from pedidos import cancelable, paginas, vencido


def test_paginas_completas():
    assert paginas(4, 2) == 2


def test_un_pedido_pendiente_se_puede_cancelar():
    assert cancelable("pendiente")


def test_un_pedido_entregado_no_se_puede_cancelar():
    assert not cancelable("entregado")


def test_un_pedido_viejo_esta_vencido():
    assert vencido(date(2026, 1, 1), date(2026, 2, 1), 3)


def test_un_pedido_de_hoy_no_esta_vencido():
    assert not vencido(date(2026, 1, 1), date(2026, 1, 1), 3)


def test_el_ultimo_dia_del_plazo_no_esta_vencido():
    assert not vencido(date(2026, 1, 1), date(2026, 1, 4), 3)


def test_el_dia_siguiente_al_plazo_esta_vencido():
    assert vencido(date(2026, 1, 1), date(2026, 1, 5), 3)
