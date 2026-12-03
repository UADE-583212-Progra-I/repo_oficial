import pytest
from src.utils import validar_id_usuario, validar_email


def test_validar_id_usuario():
    # Arrange
    id_usuario = "0"
    resultado_esperado = False
    # Act
    resultado = validar_id_usuario(id_usuario)
    # Assert
    assert resultado == resultado_esperado


@pytest.mark.parametrize('email, esperado', [
    # Happy path
    ('username@mail.com',          True),
    ('username.lastname@mail.com', True),
    ('username@mail.com.ar',       True),
    ('username1@mail.com',         True),
    # Sad path
    ('username.com',               False),
    ('username@mail',              False),
    ('@mail.com',                  False),
    ('',                           False)])

def test_validar_email_parametrizado(email, esperado):
    assert validar_email(email) == esperado