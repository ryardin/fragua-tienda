from textos import iniciales, normalizar_email, ocultar_tarjeta, slug


def test_slug():
    assert slug("Mate Grande") == "mate-grande"


def test_slug_sin_guiones_repetidos_ni_en_los_bordes():
    assert slug("Mate  de Madera ") == "mate-de-madera"
    assert slug("  Mate\tGrande  ") == "mate-grande"


def test_normalizar_email_saca_espacios():
    assert normalizar_email("  ana@mail.com ") == "ana@mail.com"


def test_ocultar_tarjeta_mantiene_el_largo():
    assert len(ocultar_tarjeta("4111222233334444")) == 16


def test_iniciales():
    assert iniciales("Ana Paz") == "AP"
