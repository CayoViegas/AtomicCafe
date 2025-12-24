from flask import Blueprint, jsonify, request
from flask_cors import cross_origin
from app.models.product import Ingrediente, Receita

main_bp = Blueprint("main", __name__)

def formatar_lista_gramatical(nomes):
    if not nomes:
        return ""
    if len(nomes) == 1:
        return nomes[0]
    
    primeira_parte = ", ".join(nomes[:-1])
    ultima_parte = nomes[-1]
    return f"{primeira_parte} e {ultima_parte}"

@main_bp.route("/")
def index():
    return jsonify({
        "message": "Bem-vindo ao Atomic Cafe API",
        "status": "online"            
    })

@main_bp.route("/ingredientes", methods=["GET"])
def listar_ingredientes():
    todos = Ingrediente.query.all()
    return jsonify([i.to_dict() for i in todos])

@main_bp.route("/pedido/validar", methods=["POST"])
def validar_pedido():
    data = request.get_json()
    ids_selecionados = data.get("ingredientes", [])

    if not ids_selecionados:
        return jsonify({"erro": "Selecione pelo menos um ingrediente"}), 400

    ingredientes_obj = Ingrediente.query.filter(Ingrediente.id.in_(ids_selecionados)).all()

    if len(ingredientes_obj) != len(set(ids_selecionados)):
        return jsonify({"erro": "Um ou mais ingredientes inválidos enviados"}), 400
    
    bases_selecionadas = [i for i in ingredientes_obj if i.tipo == "base"]
    adicionais_selecionados = [i for i in ingredientes_obj if i.tipo == "adicional"]

    if not bases_selecionadas:
        return jsonify({"erro": "Seu café precisa de pelo menos um ingrediente base"}), 400
    
    set_bases_ids = {i.id for i in bases_selecionadas}
    todas_receitas = Receita.query.all()
    receita_identificada = None

    for receita in todas_receitas:
        set_receita_ids = {i.id for i in receita.ingredientes}
        if set_bases_ids == set_receita_ids:
            receita_identificada = receita
            break

    if receita_identificada:
        nome_base = receita_identificada.nome
        is_classico = True
    else:
        nomes_bases = [b.nome for b in bases_selecionadas]
        nome_base = formatar_lista_gramatical(nomes_bases)
        is_classico = False

    if adicionais_selecionados:
        nomes_adicionais = [adj.nome for adj in adicionais_selecionados]
        juncao_adicionais = formatar_lista_gramatical(nomes_adicionais)
        nome_final = f"{nome_base} com {juncao_adicionais}"
    else:
        nome_final = nome_base

    return jsonify({
        "produto": nome_final,
        "is_classico": is_classico,
        "receita_base": nome_base,
        "ingredientes": [i.to_dict() for i in ingredientes_obj],
        "detalhes": {
            "bases": [b.nome for b in bases_selecionadas],
            "adicionais": [a.nome for a in adicionais_selecionados]
        }
    })