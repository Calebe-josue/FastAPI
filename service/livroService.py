"""
Controller, apenas lógica.

"""

from repository.connectionRepository import ConexaoBanco


class LivroService:
    def __init__(self):
        self.__banco = ConexaoBanco()

    def listar_livros(self) -> list[tuple]:
        livros = self.__banco.BuscarTodos()
        if not livros:
            raise ValueError("A lista de livros está vazia!")

        return livros

    def buscar_livro_por_id(self, id: int) -> list[tuple]:
        livros = self.__banco.BuscarId(id)
        if not livros:
            raise ValueError(f"Livro com ID {id} não encontrado no sistema.")
        return livros
    

    def criar_livro(self, dados: dict):
        if not dados:
            raise ValueError("As informações do livro não podem estar vazias!")
        
        titulo = dados.get('titulo')
        autor = dados.get('autor')

        if not titulo or not autor:
            raise ValueError("O livro precisa de um título e um autor!")

        self.__banco.Inserirlivro(titulo, autor)

    def atualizar_livro(self,id: int, dados: dict):
        if not dados:
            raise ValueError("As informações do livro não podem estar vazias!")
        

        titulo = dados.get('titulo')
        autor = dados.get('autor')

        if not titulo or not autor:
            raise ValueError("As informações do livro não podem estar vazias!")
        
        self.__banco.atualizar_livro(id,titulo,autor)

    
    def deletar_livro(self,id: int):
        self.__banco.deletar_livro(id)

