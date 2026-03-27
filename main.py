from fastapi import FastAPI, Form, HTTPException
from fastapi.responses import RedirectResponse
from sqlalchemy.orm import declarative_base, sessionmaker
from sqlalchemy import create_engine, Column, String, Integer
import random
import string

app = FastAPI()

Base = declarative_base()

class DATABASE(Base):
    __tablename__ = "database"

    id = Column(Integer, primary_key=True)
    code = Column(String, unique=True)
    original_url = Column(String, unique=True)

# DB setup
engine = create_engine("sqlite:///test.db")
SessionLocal = sessionmaker(bind=engine)
db = SessionLocal()

Base.metadata.create_all(engine)

@app.get("/")
def home():
    return {"message": "API working"}


@app.post("/og_url")
def url(original_url: str = Form(...)):

    if not original_url:
        raise HTTPException(status_code=400, detail="Provide valid URL")
    
    URL = db.query(DATABASE).filter(DATABASE.original_url == original_url).first()

    if URL :
        return {"short_code": URL.code}
    
    while True :
        code = ''.join(random.choice(string.ascii_uppercase + string.digits) for _ in range(6))

        existing = db.query(DATABASE).filter(DATABASE.code == code).first()

        if not existing:
            break


    data = DATABASE(
        code=code,
        original_url=original_url
    )

    db.add(data)
    db.commit()

    return {"short_code": code}


@app.get("/{code}")
def redirect(code : str):
    url = db.query(DATABASE).filter(DATABASE.code == code).first()

    if not url :
        raise HTTPException(status_code=404 , detail= "User Not Found")
    
    return RedirectResponse(url.original_url)
    