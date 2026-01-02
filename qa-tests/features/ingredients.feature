Feature: Ingredients Inventory
    As an API client
    I want to retrieve the full list of Ingredients
    So that I can ensure the menu is complete and correct

    Scenario: Verify all ingredients available
        Given the API is online
        When I request the ingredients list
        Then the status code should be 200
        And the list should contain all ingredients