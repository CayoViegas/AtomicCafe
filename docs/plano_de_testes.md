# Plano de Testes - Atomic Cafe

## 1. Estratégia de Testes

A estratégia adotada segue a **Pirâmide de Testes**, priorizando testes rápidos na base (Unitários) e validando o fluxo crítico no topo (E2E).

### Prioridades a Curto Prazo:
1.  **Garantia da Lógica de Negócio (Backend):** Assegurar que a identificação de receitas (Teoria de Conjuntos) funciona perfeitamente.
2.  **Integridade do Fluxo (Frontend):** Garantir que o usuário consegue enviar um pedido e visualizar o resultado.

## 2. Categorias de Testes Executadas

| Nível | Ferramenta | Cobertura |
| :--- | :--- | :--- |
| **Unitários / Integração** | Pytest | Lógica de identificação de receitas, validação de inputs e formatação de nomes. |
| **E2E (Ponta a Ponta)** | Cypress | Fluxo completo do usuário: Seleção na UI -> Envio API -> Renderização do Resultado. |

## 3. Classificação Caixa Branca vs. Caixa Preta

### Caixa Branca (White Box)
Testes que conhecem a estrutura interna do código.
* **Localização:** `backend/tests/`
* **O que foi testado:**
    * Função `formatar_lista_gramatical` (Testamos se a string é gerada corretamente).
    * Algoritmo de comparação de Sets (Testamos se {1,2} == Latte no banco em memória).
    * Validações de Payload (Se o JSON de entrada está correto).

### Caixa Preta (Black Box)
Testes que ignoram o código e focam no comportamento externo.
* **Localização:** `frontend/cypress/e2e/`
* **O que foi testado:**
    * O usuário consegue clicar no checkbox?
    * Ao clicar no botão, a mensagem de sucesso aparece verde/amarela?
    * A mensagem de erro aparece vermelha?