import pytest
from app import create_app
from app.extensions import db as _db
from app.models.product import Ingrediente, Receita

@pytest.fixture
def app():
    app = create_app(test_config={
        "TESTING": True,
        "SQLALCHEMY_DATABASE_URI": "sqlite:///:memory:"
    })

    yield app

@pytest.fixture
def client(app):
    return app.test_client()

@pytest.fixture
def db(app):
    with app.app_context():
        _db.create_all()
        yield _db
        _db.session.remove()
        _db.drop_all()

@pytest.fixture
def seed_db(app, db):
    with app.app_context():
        i1 = Ingrediente(id=1, nome="Espresso", tipo="base")
        i2 = Ingrediente(id=2, nome="Leite", tipo="base")
        i3 = Ingrediente(id=3, nome="Chocolate", tipo="base")

        i_add1 = Ingrediente(id=7, nome="Calda de Chocolate", tipo="adicional")
        i_add2 = Ingrediente(id=8, nome="Chantilly", tipo="adicional")
        i_add3 = Ingrediente(id=9, nome="Canela", tipo="adicional")

        db.session.add_all([i1, i2, i3, i_add1, i_add2, i_add3])

        mocha = Receita(nome="Mocha")
        mocha.ingredientes.append(i1)
        mocha.ingredientes.append(i2)
        mocha.ingredientes.append(i3)

        db.session.add(mocha)
        db.session.commit()