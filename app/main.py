from fastapi import FastAPI

from app.core.config import settings
from app.routers import auth, users
from app.routers import auth, users, vacancies


app = FastAPI(title=settings.app_name)

app.include_router(auth.router)
app.include_router(users.router)
app.include_router(vacancies.router)

@app.get("/health")
def health():
    return {"status": "ok"}
