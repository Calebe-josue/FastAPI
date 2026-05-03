"""
Fazer as rotas da API - GET,PUT,DELETE,POST
"""
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from service.livroService import LivroService


class Livro(BaseModel):
    titulo: str
    autor: str


router = APIRouter()
service = LivroService()


@router.get("/livros")
def obter_livros():
    try:
        return service.listar_livros()
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))


@router.get("/livros/{id}")
def obter_livro_id(id: int):
    try:
        return service.buscar_livro_por_id(id)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))


@router.put("/livros/{id}")
def editar_livro_id(id: int, dados: Livro):
    try:
        service.atualizar_livro(id, dados.dict())
        return {"message": "Livro atualizado com sucesso."}
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.post("/livros")
def incluir_livro(dados: Livro):
    try:
        service.criar_livro(dados.dict())
        return {"message": "Livro criado com sucesso."}
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.delete("/livros/{id}")
def deletar_livro(id: int):
    try:
        service.deletar_livro(id)
        return {"message": "Livro excluído com sucesso."}
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))

