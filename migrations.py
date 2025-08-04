from flask_migrate import Migrate
from game_rent_hub.factory import create_app
from game_rent_hub.database import db

app = create_app()
migrate = Migrate(app, db)
