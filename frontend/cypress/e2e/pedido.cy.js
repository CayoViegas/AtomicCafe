describe("Fluxo de Pedido - Atomic Cafe", () => {
    beforeEach(() => {
        cy.visit("/")
        cy.get("#loading", { timeout: 10000 }).should("not.be.visible")
    })

    it("Deve conseguir pedir um Clássico (Latte)", () => {
        cy.get('input[value="1"]').check()
        cy.get('input[value="2"]').check()

        cy.get('button[type="submit"]').click()

        cy.get('#resultado')
            .should("be.visible")
            .should("have.class", "success")
            .and("contain", "Latte")
            .and("contain", "RECEITA CLÁSSICA RECONHECIDA")
    })

    it("Deve conseguir pedir um Personalizado (Espresso + Canela)", () => {
        cy.get('input[value="1"]').check()
        cy.get('input[value="9"]').check()

        cy.get('button[type="submit"]').click()

        cy.get("#resultado")
            .should("be.visible")
            .should("have.class", "success")
            .and("contain", "MISTURA PERSONALIZADA")
            .and("contain", "Espresso com Canela")
    })

    it("Deve exibir erro ao tentar pedir sem ingredientes", () => {
        cy.get('button[type="submit"]').click()

        cy.get("#resultado")
            .should("be.visible")
            .should("have.class", "error")
            .and("contain", "Selecione pelo menos um ingrediente")
    })

    it("Deve validar regra de negócio: Apenas Adicional não é permitido", () => {
        cy.get('input[value="9"]').check()

        cy.get('button[type="submit"]').click()

        cy.get("#resultado")
            .should("be.visible")
            .should("have.class", "error")
            .and("contain", "precisa de pelo menos um ingrediente base")
    })
})