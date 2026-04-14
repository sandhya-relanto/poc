from sqlalchemy.orm import Session
from app.models import Signal

def store_signal(db: Session, text, competitor, intent):
    signal = Signal(text=text, competitor=competitor, intent=intent)
    db.add(signal)
    db.commit()
    db.refresh(signal)
    return signal
