# language: pt

Funcionalidade: Montagem de Café Personalizado
    Como um cliente da cafeteria Atomic Cafe
    Quero selecionar ingredientes e montar minha bebida
    Para receber um café do meu gosto

    Cenário: Identificação de Café Clássico (Latte)
        Dado que acessei o sistema de autoatendimento
        Quando seleciono o ingrediente "Espresso"
        E seleciono o ingrediente "Leite"
        E clico no botão "Processar Mistura"
        Então o sistema deve identificar a bebida como "Latte"
        E deve exibir a mensagem "RECEITA CLÁSSICA RECONHECIDA"

    Cenário: Montagem de Café Personalizado com Adicionais
        Dado que acessei o sistema de autoatendimento
        Quando seleciono o ingrediente "Espresso"
        E seleciono o ingrediente "Canela"
        E clico no botão "Processar Mistura"
        Então o sistema deve nomear a bebida como "Espresso com Canela"
        E deve exibir a mensagem "MISTURA PERSONALIZADA"

    Cenário: Validação de Pedido Vazio
        Dado que acessei o sistema
        Quando clico no botão "Processar Mistura" sem selecionar nada
        Então devo ver uma mensagem de erro "Selecione pelo menos um ingrediente"

    Cenário: Validação de Base Obrigatória
        Dado que acessei o sistema
        Quando seleciono apenas "Chantilly" (Adicional)
        E clico no botão "Processar Mistura"
        Então devo ver uma mensagem de erro indicando a necessidade de uma base