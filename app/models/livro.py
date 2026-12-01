from pydantic import BaseModel, Field, validator


class Livro(BaseModel):
    id: int = Field(gt=0)
    titulo: str = Field(min_length=1)
    autor: str = Field(min_length=1)
    ano_publicacao: int = Field(gt=0)
    disponivel: bool

    @validator("titulo", "autor")
    def texto_nao_pode_ser_vazio(cls, valor: str) -> str:
        texto_normalizado = valor.strip()
        if not texto_normalizado:
            raise ValueError("O texto não pode ser vazio.")
        return texto_normalizado
