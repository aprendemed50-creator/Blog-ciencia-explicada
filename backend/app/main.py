from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.database import Base, engine
from app.routes.post import router as post_router

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Ciência Explicada")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(post_router)

@app.get("/")
def home():
    return {"msg": "API do blog Ciência Explicada no ar!"}
