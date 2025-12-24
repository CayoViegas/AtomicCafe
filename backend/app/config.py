import os

class Config:
    DB_HOST = os.environ.get("DB_HOST", "localhost")

    SQLALCHEMY_DATABASE_URI = f"postgresql://user_cafe:how_to_find_true_love_and_happiness@{DB_HOST}:5432/atomic_cafe_db"
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    print(f"CONFIGURANDO BANCO DE DADOS EM: {DB_HOST}")