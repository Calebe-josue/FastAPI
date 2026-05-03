"""
SQL puro, apenas tratar com o sqlite
"""

import sqlite3
from pathlib import Path

class ConexaoBanco:
    def __init__(self):
        self.diretorio = Path(__file__).resolve().parent / "banco.db"

    def conectar(self):
        conexao = sqlite3.connect(self.diretorio)
        cursor = conexao.cursor()
        return conexao, cursor
    

    def CriarTabelaLivros(self) -> None:
        conexao, cursor = self.conectar()
        cursor.execute(
            """
            CREATE TABLE IF NOT EXISTS livros (
                id INTEGER NOT NULL PRIMARY KEY AUTOINCREMENT,
                titulo TEXT NOT NULL,
                autor TEXT NOT NULL
            )
            """
        )
        conexao.commit()
        conexao.close()


    def BuscarTodos(self) -> list[tuple]:
        conexao, cursor = self.conectar()
        self.CriarTabelaLivros()
        cursor.execute("SELECT * FROM livros")
        dados = cursor.fetchall()
        conexao.close()
        return dados
    

    def BuscarId(self, id: int) -> list[tuple]:
        conexao, cursor = self.conectar()
        self.CriarTabelaLivros()
        cursor.execute("SELECT * FROM livros WHERE id = ?", (id,))
        dados = cursor.fetchall()
        conexao.close()
        return dados

    def Inserirlivro(self, titulo: str, autor: str):
        conexao, cursor = self.conectar()
        self.CriarTabelaLivros()
        cursor.execute(
            "INSERT INTO livros (titulo, autor) VALUES (?, ?)",
            (titulo, autor),
        )
        conexao.commit()
        conexao.close()

    def atualizar_livro(self, id: int, titulo: str, autor: str):
        conexao, cursor = self.conectar()
        self.CriarTabelaLivros()
        cursor.execute(
            "UPDATE livros SET titulo = ?, autor = ? WHERE id = ?",
            (titulo, autor, id),
        )
        conexao.commit()
        conexao.close()


    def deletar_livro(self, id: int):
        conexao, cursor = self.conectar()
        self.CriarTabelaLivros()
        cursor.execute("DELETE FROM livros WHERE id = ?", (id,))
        conexao.commit()
        conexao.close()
