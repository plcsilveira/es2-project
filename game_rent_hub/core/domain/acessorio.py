from game_rent_hub.database import db

class Acessorio(db.Model):
    """Representa a entidade Acessorio e a tabela 'acessorios'."""

    __tablename__ = 'acessorios'

    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(100), nullable=False)

    # Chave estrangeira para o Console a que este acessório pertence
    console_id = db.Column(db.Integer, db.ForeignKey('consoles.id'), nullable=False)