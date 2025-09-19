import pytest
from calculadora import soma, subtracao


def test_soma_positivos():
    """Testa soma com números positivos."""
    assert soma(2, 3) == 5


def test_soma_negativos():
    """Testa soma com números negativos."""
    assert soma(-1, -1) == -2


def test_soma_zero():
    """Testa soma com zero."""
    assert soma(0, 5) == 5


def test_soma_invalida():
    """Testa se lança ValueError quando passa string."""
    with pytest.raises(ValueError, match="Os parâmetros devem ser números \\(int ou float\\)"):
        soma("2", 3)
    
    with pytest.raises(ValueError, match="Os parâmetros devem ser números \\(int ou float\\)"):
        soma(2, "3")
    
    with pytest.raises(ValueError, match="Os parâmetros devem ser números \\(int ou float\\)"):
        soma("a", "b")


def test_soma_numeros_grandes():
    """Testa soma com números grandes."""
    assert soma(1e10, 1e10) == 2e10


def test_subtracao_positivos():
    """Testa subtração com números positivos."""
    assert subtracao(5, 3) == 2


def test_subtracao_invalida():
    """Testa se lança ValueError na subtração com parâmetros inválidos."""
    with pytest.raises(ValueError, match="Os parâmetros devem ser números \\(int ou float\\)"):
        subtracao("5", 3)
    
    with pytest.raises(ValueError, match="Os parâmetros devem ser números \\(int ou float\\)"):
        subtracao(5, "3")
    
    with pytest.raises(ValueError, match="Os parâmetros devem ser números \\(int ou float\\)"):
        subtracao("a", "b")
