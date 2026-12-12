from main import app
from flask_sqlalchemy import SQLAlchemy


app.config['SQLALCHEMY_DATABASE_URI'] = "sqlite:///database.db"

db = SQLAlchemy()
db.init_app(app)

class Usuario(db.Model):
    table_name = "usuario"

    id = db.Column(db.Integer, primary_key = True)
    nome = db.Column(db.String(40), nullable = False)
    senha = db.Column(db.String(200), nullable = False, unique = True)

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run()
