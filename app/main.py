from fastapi import FastAPI
from app.routers.book_router import router as book_router

app = FastAPI(title="Book Catalog API")

app.include_router(book_router)


@app.get("/")
def root():
    return {"message": "Welcome to the Book Catalog API"}
