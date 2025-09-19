import pytest
from servico import cadastrar_usuario


def test_cadastro_usuario():
    """Testa cadastro de usuário válido."""
    resultado = cadastrar_usuario("João")
    assert resultado["nome"] == "João"
    assert "id" in resultado
    assert isinstance(resultado["id"], int)
    assert resultado["id"] > 0


def test_cadastro_invalido():
    """Testa se lança ValueError quando passa None ou nome vazio."""
    with pytest.raises(ValueError, match="Nome não pode ser vazio"):
        cadastrar_usuario(None)
    
    with pytest.raises(ValueError, match="Nome não pode ser vazio"):
        cadastrar_usuario("")
    
    with pytest.raises(ValueError, match="Nome não pode ser vazio"):
        cadastrar_usuario("   ")
