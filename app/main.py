from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from app.database import SessionLocal, engine
from app import models

from app.services.intent import detect_intent
from app.services.extractor import extract_competitor
from app.services.tracker import store_signal
from app.services.research import research_competitor
from app.services.battlecard import generate_battlecard

models.Base.metadata.create_all(bind=engine)

app = FastAPI()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post("/analyze/")
def analyze(text: str, db: Session = Depends(get_db)):
    intent = detect_intent(text)
    competitor = extract_competitor(text)

    store_signal(db, text, competitor, intent)

    research = research_competitor(competitor)
    battlecard = generate_battlecard("Your Company", competitor, research)

    return {"intent": intent, "competitor": competitor, "battlecard": battlecard}
