
import asyncio
import random
from typing import List, Dict, Any
from .base_collector import BaseCollector

class MockCollector(BaseCollector):
    """
    Implementação de exemplo (Mock) que gera dados fictícios para testar o sistema.
    """

    def __init__(self):
        self.iteration = 0

    async def authenticate(self) -> bool:
        # Simula uma autenticação bem-sucedida
        return True

    async def get_game_data(self) -> Dict[str, Any]:
        """
        Gera dados fictícios que mudam ligeiramente a cada chamada para simular o jogo.
        """
        self.iteration += 1
        
        # Dados de recursos
        resources = {
            "moral": 165 + random.randint(-5, 5),
            "money": 112999 + random.randint(-1000, 1000),
            "grain": "540K",
            "oil": "960",
            "iron": "21K",
            "wood": "1.6K",
            "gas": "3.8K",
            "rare_materials": "124K",
            "goods": "129K",
            "food": "3.6K"
        }

        # Dados de exércitos e tropas
        armies = [
            {
                "name": "29TH EXÉRCITO (BQ 29)",
                "status": "OCIOSO",
                "location": "Madrid",
                "troops": [
                    {
                        "type": "infantaria",
                        "strength": 137.5,
                        "speed": 25,
                        "protection": 0,
                        "health": f"{804.2 + random.uniform(-10, 10):.1f}/1060.0"
                    },
                    {
                        "type": "blindados",
                        "strength": 200.0,
                        "speed": 30,
                        "protection": 10,
                        "health": f"{900.0 + random.uniform(-10, 10):.1f}/1000.0"
                    }
                ]
            },
            {
                "name": "30TH EXÉRCITO (BQ 30)",
                "status": "MOVENDO",
                "location": "Sevilha",
                "troops": [
                    {
                        "type": "infantaria",
                        "strength": 100.0,
                        "speed": 25,
                        "protection": 0,
                        "health": f"{700.0 + random.uniform(-10, 10):.1f}/1000.0"
                    }
                ]
            }
        ]

        # Cidades e mapa (simplificado para mock)
        cities = [
            {"name": "Madrid", "owner": "Espanha", "moral": 90},
            {"name": "Lisboa", "owner": "Portugal", "moral": 85},
            {"name": "Londres", "owner": "Reino Unido", "moral": 70}
        ]

        # Tropas inimigas (simulando bandeiras vermelhas/britânicas)
        enemy_troops = [
            {
                "id": "enemy_1",
                "type": "infantaria",
                "owner": "Reino Unido",
                "location": "Proximo a Lisboa",
                "strength": 50,
                "target": "Lisboa"
            }
        ]

        # Sistema de dias do jogo
        game_day_info = {
            "current_day": 10,
            "next_day_in": f"{random.randint(0, 23)}h {random.randint(0, 59)}min"
        }

        # Diplomacia
        diplomacy = {
            "relations": {
                "Reino Unido": "Guerra",
                "Portugal": "Paz",
                "França": "Paz" if self.iteration < 3 else "Guerra"
            }
        }

        return {
            "resources": resources,
            "armies": armies,
            "cities": cities,
            "enemy_troops": enemy_troops,
            "game_day_info": game_day_info,
            "diplomacy": diplomacy,
            "timestamp": asyncio.get_event_loop().time()
        }
