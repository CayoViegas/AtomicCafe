def test_deve_identificar_mocha_classico(client, seed_db):
    response = client.post("/pedido/validar", json={
        "ingredientes": [1, 2, 3]
    })

    data = response.get_json()

    assert response.status_code == 200
    assert data["is_classico"] is True
    assert data["produto"] == "Mocha"

def test_deve_identificar_mocha_com_canela(client, seed_db):
    response = client.post("/pedido/validar", json={
        "ingredientes": [1, 2, 3, 9]
    })

    data = response.get_json()

    assert response.status_code == 200
    assert data["produto"] == "Mocha com Canela"
    assert "Canela" in data["detalhes"]["adicionais"]

def test_deve_identificar_cafe_personalizado_listando_bases(client, seed_db):
    response = client.post("/pedido/validar", json={
        "ingredientes": [1, 3]
    })

    data = response.get_json()

    assert response.status_code == 200
    assert data["is_classico"] is False
    assert data["receita_base"] == "Espresso e Chocolate"
    assert data["produto"] == "Espresso e Chocolate"

def test_deve_rejeitar_ingredientes_inexistentes(client, seed_db):
    response = client.post("/pedido/validar", json={
        "ingredientes": [1, 999]
    })

    data = response.get_json()

    assert response.status_code == 400
    assert "ingredientes inválidos" in response.get_json()["erro"]

def test_deve_rejeitar_pedido_sem_ingredientes(client, seed_db):
    response = client.post("/pedido/validar", json={
        "ingredientes": []
    })
    
    assert response.status_code == 400

def test_deve_formatar_gramatica_correta_com_tres_adicionais(client, seed_db):
    response = client.post('/pedido/validar', json={
        "ingredientes": [1, 2, 3, 7, 8, 9]
    })

    data = response.get_json()

    assert response.status_code == 200
    assert data["produto"] == "Mocha com Calda de Chocolate, Chantilly e Canela"