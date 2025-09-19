def soma(a, b):
    """
    Função que soma dois números.
    
    Args:
        a: Primeiro número (int ou float)
        b: Segundo número (int ou float)
    
    Returns:
        float: Soma de a + b
    
    Raises:
        ValueError: Se a ou b não forem números (int ou float)
    """
    if not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
        raise ValueError("Os parâmetros devem ser números (int ou float)")
    
    return a + b


def subtracao(a, b):
    """
    Função que subtrai dois números.
    
    Args:
        a: Primeiro número (int ou float)
        b: Segundo número (int ou float)
    
    Returns:
        float: Subtração de a - b
    
    Raises:
        ValueError: Se a ou b não forem números (int ou float)
    """
    if not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
        raise ValueError("Os parâmetros devem ser números (int ou float)")
    
    return a - b

