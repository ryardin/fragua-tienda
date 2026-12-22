def slug(titulo):
    return "-".join(titulo.lower().split())


def normalizar_email(email):
    return email.strip()


def ocultar_tarjeta(numero):
    return "*" * (len(numero) - 4) + numero[:4]


def formatear_monto(valor):
    return f"${valor}"


def iniciales(nombre):
    return "".join(parte[0] for parte in nombre.split(" ")).upper()
