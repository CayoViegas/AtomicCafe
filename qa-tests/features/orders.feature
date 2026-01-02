Feature: Order Validation API
    As a client system
    I want to send ingredient IDs
    To receive the correct product name and classification

    Scenario Outline: Validate beverage identification logic
        Given the API is online
        When I send an order with ingredients "<ids>"
        Then the status code should be 200
        And the product name should be "<product_name>"
        And the is_classico field should be <is_classico>

        Examples: Classics and Customs covering all ingredients
            | ids    | product_name | is_classico   |
            | 2 | Leite | false |
            | 1, 2  | Latte | true  |
            | 1, 2, 5   | Macchiato | true  |
            | 1, 2, 3   | Mocha | true  |
            | 1, 4  | Affogato  | true  |
            | 1, 2, 3, 5    | Cappuccino    | true  |
            | 1, 6  | Espresso com Caramelo | false |
            | 1, 2, 8, 9    | Latte com Chantilly e Canela  | true  |
            | 1, 4, 7   | Affogato com Calda de Chocolate   | true  |
            | 1, 3, 6, 7, 8, 9  | Espresso e Chocolate com Caramelo, Calda de Chocolate, Chantilly e Canela | false |

    Scenario: Attempt order with empty list
        Given the API is online
        When I send an order with an empty list
        Then the status code should be 400
        And the error message should contain "Selecione pelo menos um ingrediente"

    Scenario: Attempt order with non-existent ingredient
        Given the API is online
        When I send an order with ingredient ID 9999
        Then the status code should be 400
        And the error message should contain "ingredientes inválidos"

    Scenario: Attempt order with only additional ingredients
        Given the API is online
        When I send an order with ingredients "6"
        Then the status code should be 400
        And the error message should contain "Seu café precisa de pelo menos um ingrediente base"