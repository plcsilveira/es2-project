
from flask_sqlalchemy import SQLAlchemy

# Esta instância 'db' será criada aqui e importada em outros lugares
# (nos modelos e na factory) para garantir que todos usem o mesmo objeto.
db = SQLAlchemy()