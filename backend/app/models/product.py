from app.extensions import db

composicao_receita = db.Table(
    "composicao_receita",
    db.Column("receita_id", db.Integer, db.ForeignKey("receitas_classicas.id"), primary_key=True),
    db.Column("ingrediente_id", db.Integer, db.ForeignKey("ingredientes.id"), primary_key=True),
)

class Ingrediente(db.Model):
    __tablename__ = "ingredientes"
    
    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(100), unique=True, nullable=False)
    tipo = db.Column(db.String(20), nullable=False)

    def to_dict(self):
        return {"id": self.id, "nome": self.nome, "tipo": self.tipo}
    
class Receita(db.Model):
    __tablename__ = "receitas_classicas"
    
    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(100), unique=True, nullable=False)
    
    # Relacionamento
    ingredientes = db.relationship("Ingrediente", secondary=composicao_receita, backref="receitas")