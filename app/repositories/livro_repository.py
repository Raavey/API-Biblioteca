from app.exceptions.livro_nao_encontrado import LivroNaoEncontradoError
from app.models.livro import Livro


class LivroRepository:
    def __init__(self) -> None:
        self._livros: list[Livro] = [
            Livro(
                id=1,
                titulo="Dom Casmurro",
                autor="Machado de Assis",
                ano_publicacao=1899,
                disponivel=True,
            ),
            Livro(
                id=2,
                titulo="O Cortiço",
                autor="Aluísio Azevedo",
                ano_publicacao=1890,
                disponivel=False,
            ),
            Livro(
                id=3,
                titulo="A Hora da Estrela",
                autor="Clarice Lispector",
                ano_publicacao=1977,
                disponivel=True,
            ),
            Livro(
                id=4,
                titulo="Capitães da Areia",
                autor="Jorge Amado",
                ano_publicacao=1937,
                disponivel=True,
            ),
            Livro(
                id=5,
                titulo="Vidas Secas",
                autor="Graciliano Ramos",
                ano_publicacao=1938,
                disponivel=False,
            ),
        ]

    def listar(self) -> list[Livro]:
        return self._livros.copy()

    def buscar_por_id(self, livro_id: int) -> Livro:
        for livro in self._livros:
            if livro.id == livro_id:
                return livro
        raise LivroNaoEncontradoError(
            f"Livro com id {livro_id} não encontrado."
        )
