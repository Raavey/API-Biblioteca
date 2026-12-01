from fastapi import APIRouter, HTTPException, Path, status

from app.exceptions.livro_nao_encontrado import LivroNaoEncontradoError
from app.models.livro import Livro
from app.repositories.livro_repository import LivroRepository

router = APIRouter()
livro_repository = LivroRepository()


@router.get("/livros", response_model=list[Livro], status_code=status.HTTP_200_OK)
def listar_livros() -> list[Livro]:
    return livro_repository.listar()


@router.get(
    "/livros/{livro_id}",
    response_model=Livro,
    status_code=status.HTTP_200_OK,
)
def buscar_livro(livro_id: int = Path(..., gt=0)) -> Livro:
    try:
        return livro_repository.buscar_por_id(livro_id)
    except LivroNaoEncontradoError as erro:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(erro),
        ) from erro
