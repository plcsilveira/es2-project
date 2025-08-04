from flask_migrate import Migrate
from game_rent_hub.factory import create_app
from game_rent_hub.database import db
from dotenv import load_dotenv
load_dotenv()  # carrega variáveis do .flaskenv

# Chama a fábrica para criar nossa aplicação configurada
app = create_app()
migrate = Migrate(app, db)

if __name__ == '__main__':
    # Roda o servidor de desenvolvimento do Flask.
    # debug=True faz o servidor reiniciar automaticamente quando você altera um arquivo.
    app.run(debug=True)