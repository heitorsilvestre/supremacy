
from typing import List, Dict, Any, Optional

class Analyzer:
    """
    Motor de análise que compara o estado atual com o anterior para detectar eventos.
    """

    def __init__(self, config: Dict[str, Any]):
        self.config = config
        self.previous_state: Optional[Dict[str, Any]] = None

    def analyze(self, current_state: Dict[str, Any]) -> List[Dict[str, Any]]:
        """
        Compara o estado atual com o anterior e retorna uma lista de alertas detectados.
        """
        alerts = []

        if not self.previous_state:
            self.previous_state = current_state
            return alerts

        # 1. Verificar mudanças nos recursos
        current_resources = current_state.get("resources", {})
        previous_resources = self.previous_state.get("resources", {})

        if current_resources.get("moral") < previous_resources.get("moral", current_resources.get("moral")):
            alerts.append({
                "type": "MORALE_DROP",
                "severity": "MEDIUM",
                "message": f"📉 A moral geral caiu de {previous_resources.get('moral')} para {current_resources.get('moral')}."
            })
        
        # Exemplo: Alerta se o dinheiro cair significativamente
        money_drop_threshold = self.config.get("alerts", {}).get("money_drop_threshold", 5000)
        if previous_resources.get("money", 0) - current_resources.get("money", 0) > money_drop_threshold:
            alerts.append({
                "type": "MONEY_DROP",
                "severity": "LOW",
                "message": f"💸 O dinheiro caiu significativamente: {previous_resources.get('money')} -> {current_resources.get('money')}."
            })

        # 2. Verificar status dos exércitos
        current_armies = current_state.get("armies", [])
        previous_armies = self.previous_state.get("armies", [])

        for curr_army in current_armies:
            prev_army = next((a for a in previous_armies if a["name"] == curr_army["name"]), None)
            if prev_army and prev_army["status"] != curr_army["status"]:
                alerts.append({
                    "type": "ARMY_STATUS_CHANGE",
                    "severity": "INFO",
                    "message": f"🎖️ O exército '{curr_army['name']}' mudou de status de '{prev_army['status']}' para '{curr_army['status']}'."
                })
            
            # Verificar saúde das tropas
            for curr_troop in curr_army.get("troops", []):
                prev_troop = next((t for t in prev_army.get("troops", []) if t["type"] == curr_troop["type"]), None) if prev_army else None
                if prev_troop:
                    curr_health_val = float(curr_troop["health"].split('/')[0])
                    prev_health_val = float(prev_troop["health"].split('/')[0])
                    if curr_health_val < prev_health_val:
                        alerts.append({
                            "type": "TROOP_HEALTH_DROP",
                            "severity": "MEDIUM",
                            "message": f"🩹 A saúde da tropa '{curr_troop['type']}' do exército '{curr_army['name']}' diminuiu: {prev_health_val:.1f} -> {curr_health_val:.1f}."
                        })

        # 3. Verificar tropas inimigas próximas (bandeiras vermelhas/britânicas)
        current_enemy_troops = current_state.get("enemy_troops", [])
        previous_enemy_troops = self.previous_state.get("enemy_troops", [])

        for curr_enemy_troop in current_enemy_troops:
            # Se uma nova tropa inimiga aparecer ou se aproximar de uma cidade nossa
            if curr_enemy_troop["owner"] == "Reino Unido" and curr_enemy_troop["target"] == "Madrid": # Exemplo de alvo
                prev_enemy_troop = next((t for t in previous_enemy_troops if t["id"] == curr_enemy_troop["id"]), None)
                if not prev_enemy_troop:
                    alerts.append({
                        "type": "ENEMY_TROOP_SIGHTED",
                        "severity": "HIGH",
                        "message": f"🚨 Tropas inimigas do Reino Unido avistadas perto de {curr_enemy_troop['target']}! Tipo: {curr_enemy_troop['type']}, Força: {curr_enemy_troop['strength']}."
                    })

        # 4. Verificar Mudanças Diplomáticas
        curr_diplomacy = current_state.get("diplomacy", {}).get("relations", {})
        prev_diplomacy = self.previous_state.get("diplomacy", {}).get("relations", {})
        
        for nation, relation in curr_diplomacy.items():
            if nation in prev_diplomacy and prev_diplomacy[nation] != relation:
                alerts.append({
                    "type": "DIPLOMACY_CHANGE",
                    "severity": "HIGH" if relation == "Guerra" else "MEDIUM",
                    "message": f"🤝 Mudança diplomática: {nation} alterou status de {prev_diplomacy[nation]} para {relation}."
                })

        # Atualiza o estado anterior para a próxima análise
        self.previous_state = current_state
        return alerts
