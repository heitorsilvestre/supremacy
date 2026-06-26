import asyncio
import yaml
import logging
import signal
from analyzer import Analyzer
from notifications import NotificationSystem
from mock_collector import MockCollector

# Configuração básica de logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler("monitor.log"),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger("SupremacyMonitor")

class MonitorServer:
    def __init__(self, config_path: str):
        self.config_path = config_path
        self.config = self.load_config()
        self.collector = MockCollector() # Aqui o usuário trocaria pelo plugin real
        self.analyzer = Analyzer(self.config)
        self.notifier = NotificationSystem(self.config)
        self.running = True

    def load_config(self):
        try:
            with open(self.config_path, 'r') as f:
                return yaml.safe_load(f)
        except Exception as e:
            logger.error(f"Erro ao carregar configuração: {e}")
            return {}

    async def run(self):
        logger.info("Iniciando Servidor de Monitoramento Supremacy 1914...")
        
        # Autenticação inicial
        if not await self.collector.authenticate():
            logger.error("Falha na autenticação do coletor. Encerrando.")
            return

        check_interval = self.config.get("check_interval", 300)

        while self.running:
            try:
                logger.info("Verificando estado do jogo...")
                
                # 1. Coleta de dados
                game_data = await self.collector.get_game_data()
                
                # 2. Análise
                alerts = self.analyzer.analyze(game_data)
                
                # 3. Notificação
                if alerts:
                    logger.info(f"{len(alerts)} alertas detectados! Enviando notificações...")
                    await self.notifier.send_all(alerts)
                else:
                    logger.info("Nenhum evento relevante detectado.")

            except Exception as e:
                logger.error(f"Erro durante o loop de monitoramento: {e}", exc_info=True)
                # Espera um pouco antes de tentar novamente em caso de erro
                await asyncio.sleep(60)
                continue

            # Aguarda o próximo intervalo
            await asyncio.sleep(check_interval)

    def stop(self):
        logger.info("Encerrando servidor...")
        self.running = False

async def main():
    server = MonitorServer("config.yaml")
    
    # Lidar com sinais de interrupção (Ctrl+C)
    loop = asyncio.get_running_loop()
    for sig in (signal.SIGINT, signal.SIGTERM):
        loop.add_signal_handler(sig, server.stop)

    await server.run()

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        pass
