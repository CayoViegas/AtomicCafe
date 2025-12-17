from flask import Blueprint, jsonify
from app.models.product import Ingrediente

main_bp = Blueprint('main', __name__)

@main_bp.route('/')
def index():
    return jsonify({"message": "Bem-vindo ao Atomic Cafe API"})

@main_bp.route('/ingredientes', methods=['GET'])
def listar_ingredientes():
    todos = Ingrediente.query.all()
    return jsonify([i.to_dict() for i in todos])