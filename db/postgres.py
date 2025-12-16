from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

def init_postgres(app):
    db.init_app(app)