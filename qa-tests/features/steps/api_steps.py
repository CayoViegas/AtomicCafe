from behave import given, when, then
import requests

@given("the API is online")
def step_check_api(context):
    try:
        response = requests.get(context.base_url)
        assert response.status_code == 200
    except requests.exceptions.ConnectionError:
        assert False, "API is unreachable. Is Docker running?"

@when("I request the ingredients list")
def step_get_ingredients(context):
    endpoint = f"{context.base_url}/ingredientes"
    context.response = requests.get(endpoint)

@when('I send an order with ingredients "{ids_string}"')
def step_send_order(context, ids_string):
    if not ids_string:
        lista_ids = []
    else:
        lista_ids = [int(x.strip()) for x in ids_string.split(",")]

    endpoint = f"{context.base_url}/pedido/validar"
    context.response = requests.post(endpoint, json={"ingredientes": lista_ids})

@when("I send an order with an empty list")
def step_send_empty(context):
    endpoint = f"{context.base_url}/pedido/validar"
    context.response = requests.post(endpoint, json={"ingredientes": []})

@when("I send an order with ingredient ID {inv_id}")
def step_send_invalid(context, inv_id):
    endpoint = f"{context.base_url}/pedido/validar"
    context.response = requests.post(endpoint, json={"ingredientes": [1, int(inv_id)]})

@then("the status code should be {status_code}")
def step_validate_status(context, status_code):
    assert context.response.status_code == int(status_code), \
        f"Expected {status_code}, got {context.response.status_code}. Body: {context.response.text}\nURL:{context.response.url}"
    
@then('the list should contain all ingredients')
def step_validate_ingredient_in_list(context):
    data = context.response.json()
    ingredient_list = []
    for ingredient in data:
        ingredient_list.append(ingredient.get("nome").lower())
    
    required_ingredients = ["Espresso", "Leite", "Chocolate", "Sorvete de Creme", "Espuma", "Caramelo", "Calda de Chocolate", "Chantilly", "Canela"]

    for ingredient in required_ingredients:
        assert ingredient.lower() in ingredient_list, f"Ingredient '{ingredient}' not found in list"

@then('the product name should be "{expected_name}"')
def step_validate_product_name(context, expected_name):
    data = context.response.json()
    received = data.get("produto")
    assert received == expected_name, f"Expected '{expected_name}', got '{received}'"

@then("the is_classico field should be {boolean_val}")
def step_validate_is_classico(context, boolean_val):
    data = context.response.json()
    expected = True if boolean_val.lower() == "true" else False
    received = data.get("is_classico")
    assert received == expected, f"Expected is_classico={expected}, got {received}"

@then('the error message should contain "{msg}"')
def step_validate_error_msg(context, msg):
    data = context.response.json()
    received_error = data.get("erro", "")
    assert msg in received_error, f"Message '{msg}' not found in error: '{received_error}'"