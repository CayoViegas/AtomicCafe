from app import create_app
from app.extensions import db
from app.models.product import Ingrediente, Receita

app = create_app()

def run_seed():
    """
    Populates the database with the initial ingredients and recipes.
    WARNING: This erases existing data in the product tables!
    """

    with app.app_context():
        print("Initiating the Atomic Cafe Supply Protocol...")
        db.session.execute(db.text("DELETE FROM composicao_receita"))

        db.session.query(Receita).delete()
        db.session.query(Ingrediente).delete()
        db.session.commit()
        print("Vault cleared. Inserting supplies...")

        ingrediente_objs = {}

        dados_ingredientes = [
            # Bases
            ("Espresso", "base"),
            ("Leite", "base"),
            ("Chocolate", "base"),
            ("Sorvete de Creme", "base"),
            ("Espuma", "base"),
            # Additional
            ("Caramelo", "adicional"),
            ("Calda de Chocolate", "adicional"),
            ("Chantilly", "adicional"),
            ("Canela", "adicional"),
        ]

        for nome, tipo in dados_ingredientes:
            ing = Ingrediente(nome=nome, tipo=tipo)
            db.session.add(ing)
            ingrediente_objs[nome] = ing

        db.session.commit()
        print(f"{len(dados_ingredientes)} ingredients in stock.")

        dados_receitas = {
            "Macchiato": ["Espresso", "Leite", "Espuma"],
            "Latte": ["Espresso", "Leite"],
            "Mocha": ["Espresso", "Leite", "Chocolate"],
            "Affogato": ["Sorvete de Creme", "Espresso"],
            "Cappuccino": ["Espresso", "Leite", "Espuma", "Chocolate"]
        }

        for nome_receita, lista_ingredientes in dados_receitas.items():
            nova_receita = Receita(nome=nome_receita)

            for nome_ing in lista_ingredientes:
                ing_obj = ingrediente_objs.get(nome_ing)
                if ing_obj:
                    nova_receita.ingredientes.append(ing_obj)

            db.session.add(nova_receita)
        
        db.session.commit()
        print(f"{len(dados_receitas)} classic recipes archived on the terminal.")
        print("Atomic Cafe ready to serve!")
        
if __name__ == "__main__":
    run_seed()