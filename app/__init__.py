# app/__init__.py

from flask import Flask
from .db import db

def create_app():
    app = Flask(__name__)
    app.config.from_object('config.Config')

    db.init_app(app)

    from .routes import main
    app.register_blueprint(main)

    return app


""""
Em caso de separar as rotas em arquivos separados || futuro projeto


from flask import Flask
from .db import db

def create_app():
    app = Flask(__name__)
    app.config.from_object("config.Config")

    db.init_app(app)

    from .routes.main import main
    from .routes.movimentacoes import movimentacoes
    from .routes.usuarios import usuarios

    app.register_blueprint(main)
    app.register_blueprint(movimentacoes)
    app.register_blueprint(usuarios)

    return app
"""