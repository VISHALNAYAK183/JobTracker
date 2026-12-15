from app.extensions import db

class Application(db.Model):
    __tablename__="applications"
    
    id=db.Column(db.Integer, primary_key=True)
    company=db.Column(db.String(100), nullable=False)
    role=db.Column(db.String(100), nullable=False)
    status=db.Column(db.String(100), nullable=False,default="Applied")