from abc import ABC, abstractmethod
from typing import List, Dict, Any

class BaseCollector(ABC):
    """
    Classe base abstrata que define a interface para coleta de dados do Supremacy 1914.
    Qualquer nova implementação de coleta deve herdar desta classe.
    """

    @abstractmethod
    async def get_game_data(self) -> Dict[str, Any]:
        """
        Método principal para obter todos os dados relevantes do estado atual do jogo.
        Deve retornar um dicionário contendo informações sobre:
        - batalhas
        - tropas (próprias e inimigas detectadas)
        - províncias (status e moral)
        - movimentos
        - diplomacia
        """
        pass

    @abstractmethod
    async def authenticate(self) -> bool:
        """
        Método para realizar a autenticação no jogo ou API.
        """
        pass
