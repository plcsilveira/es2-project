class Config:
    # A string agora aponta para o banco rodando no Docker
    SQLALCHEMY_DATABASE_URI = 'postgresql://admin:admin@localhost:5432/locadora_db'
    SQLALCHEMY_TRACK_MODIFICATIONS = False