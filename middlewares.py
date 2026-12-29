import os


def validar_id(id):
    return id.isdigit()


def validar_dados_figure(dados):
    if not isinstance(dados, dict):
        return False

    if not dados.get('nome'):
        return False

    preco = dados.get('preco')

    if isinstance(preco, bool) or not isinstance(preco, (int, float)):
        return False

    if preco <= 0:
        return False

    return True


def validar_altura_figure(dados):
    if not isinstance(dados, dict):
        return False

    altura = dados.get('altura')

    if isinstance(altura, bool) or not isinstance(altura, (int, float)):
        return False

    if altura <= 0:
        return False

    return True


def validar_usuario(dados):
    if not isinstance(dados, dict):
        return False

    if not dados.get('nome'):
        return False

    email = dados.get('email')

    if not isinstance(email, str) or '@' not in email:
        return False

    if not dados.get('senha'):
        return False

    return True


def validar_login(dados):
    if not isinstance(dados, dict):
        return False

    return bool(dados.get('email') and dados.get('senha'))


def verificar_arquivo(caminho):
    return os.path.exists(caminho)