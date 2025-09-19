import sqlite3
from typing import Tuple, Dict, Any


def conectar_banco() -> Tuple[sqlite3.Connection, sqlite3.Cursor]:
    """
    Cria uma conexão com banco SQLite em memória e cria a tabela usuarios.
    
    Returns:
        Tuple[sqlite3.Connection, sqlite3.Cursor]: Conexão e cursor do banco
    """
    # Cria conexão com banco em memória
    conn = sqlite3.connect(':memory:')
    cursor = conn.cursor()
    
    # Cria tabela usuarios
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS usuarios (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL
        )
    ''')
    
    # Confirma as alterações
    conn.commit()
    
    return conn, cursor


def cadastrar_usuario(nome: str) -> Dict[str, Any]:
    """
    Cadastra um novo usuário no banco de dados.
    
    Args:
        nome (str): Nome do usuário a ser cadastrado
    
    Returns:
        Dict[str, Any]: Dicionário com os dados do usuário cadastrado (id e nome)
    
    Raises:
        ValueError: Se o nome for vazio ou None
    """
    if not nome or not nome.strip():
        raise ValueError("Nome não pode ser vazio")
    
    # Conecta ao banco
    conn, cursor = conectar_banco()
    
    try:
        # Insere o usuário
        cursor.execute('INSERT INTO usuarios (nome) VALUES (?)', (nome.strip(),))
        
        # Obtém o ID do usuário inserido
        usuario_id = cursor.lastrowid
        
        # Faz commit das alterações
        conn.commit()
        
        # Busca o usuário cadastrado
        cursor.execute('SELECT id, nome FROM usuarios WHERE id = ?', (usuario_id,))
        resultado = cursor.fetchone()
        
        if resultado:
            usuario = {
                'id': resultado[0],
                'nome': resultado[1]
            }
            return usuario
        else:
            raise Exception("Erro ao buscar usuário cadastrado")
            
    finally:
        # Fecha a conexão
        conn.close()
