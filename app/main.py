from fastapi import FastAPI

from app.api.routes.livros import router as livros_router

app = FastAPI(
    title="API de Consulta - Biblioteca",
    description="Consulte os livros cadastrados no acervo.",
    version="1.0.0",
)

app.include_router(livros_router)
