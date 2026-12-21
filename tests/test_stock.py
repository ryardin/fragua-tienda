from stock import alcanza, descontar, disponible, faltantes, reponer


def test_disponible():
    assert disponible(5, 2) == 3


def test_alcanza_con_sobrante():
    assert alcanza(5, 2)


def test_no_alcanza():
    assert not alcanza(1, 2)


def test_reponer_un_producto_existente():
    stock = {"mate": 1}
    reponer(stock, "mate", 4)
    assert stock == {"mate": 5}


def test_faltantes():
    assert faltantes({"mate": 1, "yerba": 9}, 5) == ["mate"]


def test_descontar():
    stock = {"mate": 5}
    descontar(stock, "mate", 2)
    assert stock == {"mate": 3}
