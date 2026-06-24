from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class Details(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), unique=True, nullable=False)
    age = db.Column(db.Integer)
    dob = db.Column(db.String(50))

    def __repr__(self):
        return self.name
        