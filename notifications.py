import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import requests
import asyncio
from typing import Dict, Any, List

class NotificationSystem:
    """
    Sistema extensível para envio de notificações por múltiplos canais.
    """

    def __init__(self, config: Dict[str, Any]):
        self.config = config.get("notifications", {})

    async def send_all(self, alerts: List[Dict[str, Any]]):
        """
        Envia uma lista de alertas para todos os canais habilitados.
        """
        if not alerts:
            return

        message = "📢 **SUPREMACY 1914 MONITOR** 📢\n\n"
        for alert in alerts:
            message += f"{alert['message']}\n"

        tasks = []
        if self.config.get("telegram", {}).get("enabled"):
            tasks.append(self.send_telegram(message))
        
        if self.config.get("email", {}).get("enabled"):
            tasks.append(self.send_email(message))

        if tasks:
            await asyncio.gather(*tasks)

    async def send_telegram(self, message: str):
        """
        Envia mensagem via Telegram Bot API.
        """
        tel_config = self.config.get("telegram", {})
        token = tel_config.get("token")
        chat_id = tel_config.get("chat_id")

        if not token or not chat_id:
            print("Configuração do Telegram incompleta.")
            return

        url = f"https://api.telegram.org/bot{token}/sendMessage"
        payload = {
            "chat_id": chat_id,
            "text": message,
            "parse_mode": "Markdown"
        }

        try:
            # Usando loop.run_in_executor para não bloquear o asyncio com requests síncrono
            loop = asyncio.get_event_loop()
            response = await loop.run_in_executor(None, lambda: requests.post(url, json=payload))
            if response.status_code != 200:
                print(f"Erro ao enviar Telegram: {response.text}")
        except Exception as e:
            print(f"Falha na notificação Telegram: {e}")

    async def send_email(self, message: str):
        """
        Envia mensagem via SMTP (Email).
        """
        mail_config = self.config.get("email", {})
        try:
            msg = MIMEMultipart()
            msg['From'] = mail_config.get("sender_email")
            msg['To'] = mail_config.get("receiver_email")
            msg['Subject'] = "Alerta Supremacy 1914"

            msg.attach(MIMEText(message, 'plain'))

            loop = asyncio.get_event_loop()
            await loop.run_in_executor(None, self._send_smtp, mail_config, msg)
        except Exception as e:
            print(f"Falha na notificação Email: {e}")

    def _send_smtp(self, config, msg):
        server = smtplib.SMTP(config.get("smtp_server"), config.get("smtp_port"))
        server.starttls()
        server.login(config.get("sender_email"), config.get("sender_password"))
        server.send_message(msg)
        server.quit()
