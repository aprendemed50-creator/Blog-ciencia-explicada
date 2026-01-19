from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app.models.post import Post
from app.schemas.post import PostCreate, PostResponse

router = APIRouter(prefix="/posts", tags=["Blog"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/", response_model=PostResponse)
def criar_post(post: PostCreate, db: Session = Depends(get_db)):
    novo = Post(**post.dict())
    db.add(novo)
    db.commit()
    db.refresh(novo)
    return novo

@router.get("/", response_model=list[PostResponse])
def listar_posts(db: Session = Depends(get_db)):
    return db.query(Post).order_by(Post.data_publicacao.desc()).all()

@router.get("/{post_id}", response_model=PostResponse)
def buscar_post(post_id: int, db: Session = Depends(get_db)):
    post = db.query(Post).filter(Post.id == post_id).first()
    if not post:
        raise HTTPException(404, "Post não encontrado")
    return post

@router.put("/{post_id}", response_model=PostResponse)
def atualizar_post(post_id: int, dados: PostCreate, db: Session = Depends(get_db)):
    post = db.query(Post).filter(Post.id == post_id).first()
    if not post:
        raise HTTPException(404, "Post não encontrado")
    for k, v in dados.dict().items():
        setattr(post, k, v)
    db.commit()
    db.refresh(post)
    return post

@router.delete("/{post_id}")
def deletar_post(post_id: int, db: Session = Depends(get_db)):
    post = db.query(Post).filter(Post.id == post_id).first()
    if not post:
        raise HTTPException(404, "Post não encontrado")
    db.delete(post)
    db.commit()
    return {"msg": "Post deletado"}

