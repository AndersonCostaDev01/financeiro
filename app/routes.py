# app/routes.py 

from flask import Blueprint

main = Blueprint('main', __name__)

@main.route('/')
def home():
    return (
        "aplicação esta rodando corretamente"
    )

@main.route('/movimentacoes')
def movimentacoes():
    return (
        "movimentacoes"
    )