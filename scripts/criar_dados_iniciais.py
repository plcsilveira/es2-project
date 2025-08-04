from pathlib import Path
import sys
sys.path.append(str(Path(__file__).parent.parent))

from game_rent_hub.factory import create_app
from game_rent_hub.database import db
from game_rent_hub.core.domain.jogo import Jogo
from game_rent_hub.core.domain.plataforma import Plataforma
from game_rent_hub.core.domain.jogo_plataforma import JogoPlataforma

def criar_dados_iniciais():
    app = create_app()
    
    with app.app_context():
        # Criar plataformas
        ps5 = Plataforma(nome="PlayStation 5")
        xbox = Plataforma(nome="Xbox Series X")
        
        # Criar jogos
        god_of_war = Jogo(
            titulo="God of War Ragnarök"
        )
        
        halo = Jogo(
            titulo="Halo Infinite"
        )
        
        # Adicionar ao banco
        db.session.add_all([ps5, xbox, god_of_war, halo])
        db.session.commit()
        
        # Criar associações jogo-plataforma
        gow_ps5 = JogoPlataforma(
            jogo_id=god_of_war.id,
            plataforma_id=ps5.id, 
            preco_diario=10.0
        )
        
        halo_xbox = JogoPlataforma(
            jogo_id=halo.id,
            plataforma_id=xbox.id,
            preco_diario=8.0
        )
        
        # Salvar associações
        db.session.add_all([gow_ps5, halo_xbox])
        db.session.commit()

if __name__ == '__main__':
    criar_dados_iniciais()
    print("✅ Dados iniciais criados com sucesso!")
