import uuid
from datetime import datetime
from .db import db

class User(db.Model):
    __tablename__ = "users"

    user_id = db.Column(db.String, primary_key=True, default=lambda: str(uuid.uuid4()))
    signup_time = db.Column(db.DateTime, default=datetime.utcnow)
    source = db.Column(db.String, nullable=True)
    device = db.Column(db.String, nullable=True)


class Event(db.Model):
    __tablename__ = "events"

    event_id = db.Column(db.String, primary_key=True, default=lambda: str(uuid.uuid4()))
    user_id = db.Column(db.String, db.ForeignKey("users.user_id"), nullable=False)
    event_name = db.Column(db.String, nullable=False)
    event_time = db.Column(db.DateTime, default=datetime.utcnow)
    session_id = db.Column(db.String, nullable=True)
