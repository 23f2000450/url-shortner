from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()


class Urls(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    url = db.Column(db.Text, nullable=False)
    shorted = db.Column(db.Text, nullable=False, unique=True)
    footstep = db.Column(db.Integer, default=0)
