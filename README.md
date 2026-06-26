# Supremacy 1914 Monitor e Alertas

Este projeto implementa um sistema de monitoramento e alertas para o jogo Supremacy 1914, desenvolvido em Python. Ele é projetado para rodar continuamente, coletando dados do jogo (através de um plugin configurável), analisando-os para detectar eventos importantes e enviando alertas através de múltiplos canais de notificação.

## Funcionalidades

- **Módulo de Coleta de Dados (Plugin):** Interface abstrata para coleta de dados do jogo, com uma implementação de exemplo (mock) para testes.
- **Motor de Análise:** Compara o estado atual do jogo com o anterior para detectar eventos como novas batalhas, aproximação de exércitos inimigos, ameaças navais, quedas de moral em províncias e mudanças diplomáticas.
- **Sistema de Notificações:** Suporte para envio de alertas via Telegram e Email, com arquitetura extensível para outros canais.
- **Servidor 24h:** Loop principal robusto que verifica o estado do jogo em intervalos configuráveis.
- **Configuração Flexível:** Todas as configurações são gerenciadas através de um arquivo `config.yaml`.
- **Pronto para Docker:** Inclui um `Dockerfile` para facilitar a implantação em ambientes de servidor.

## Estrutura do Projeto

```
supremacy-monitor/
├── config.yaml
├── main.py
├── requirements.txt
├── Dockerfile
├── README.md
├── core/
│   └── analyzer.py
├── plugins/
│   ├── base_collector.py
│   └── mock_collector.py
└── utils/
    └── notifications.py
```

- `config.yaml`: Arquivo de configuração principal.
- `main.py`: Ponto de entrada do servidor de monitoramento.
- `requirements.txt`: Lista de dependências Python.
- `Dockerfile`: Definição para construção da imagem Docker.
- `README.md`: Este arquivo de documentação.
- `core/analyzer.py`: Contém a lógica do motor de análise.
- `plugins/base_collector.py`: Define a interface para os coletores de dados.
- `plugins/mock_collector.py`: Implementação de exemplo do coletor com dados fictícios.
- `utils/notifications.py`: Gerencia o envio de notificações.

## Instalação e Configuração

### Pré-requisitos

- Python 3.10+ (ou Docker)
- `pip` (gerenciador de pacotes Python)

### 1. Clonar o Repositório (ou baixar os arquivos)

```bash
git clone <URL_DO_SEU_REPOSITORIO>
cd supremacy-monitor
```

### 2. Instalar Dependências

```bash
pip install -r requirements.txt
```

### 3. Configurar `config.yaml`

Edite o arquivo `config.yaml` na raiz do projeto para ajustar as configurações conforme suas necessidades. Um exemplo básico já está fornecido.

```yaml
# Configurações do Monitor de Supremacy 1914

# Intervalo de verificação em segundos (padrão 5 minutos = 300s)
check_interval: 300

# Configurações de Notificação
notifications:
  telegram:
    enabled: false
    token: "SEU_TELEGRAM_BOT_TOKEN"
    chat_id: "SEU_CHAT_ID"
  
  email:
    enabled: false
    smtp_server: "smtp.gmail.com"
    smtp_port: 587
    sender_email: "seu_email@gmail.com"
    sender_password: "sua_senha_app"
    receiver_email: "destino@email.com"

# Limiares e Configurações de Alerta
alerts:
  min_morale_drop: 5          # Queda mínima de moral para alertar
  border_proximity_km: 50     # Distância para considerar aproximação de fronteira
  naval_threat_range: 100     # Distância para ameaça marítima
```

#### Configuração do Telegram

1. **Crie um Bot no Telegram:**
   - Inicie uma conversa com o BotFather no Telegram.
   - Envie `/newbot` e siga as instruções para criar seu bot. Você receberá um `token` (ex: `123456:ABC-DEF1234ghIkl-789_jkl`).
   - Guarde este `token`.

2. **Obtenha seu Chat ID:**
   - Inicie uma conversa com seu novo bot.
   - Envie uma mensagem qualquer para ele.
   - Acesse `https://api.telegram.org/bot<SEU_TOKEN>/getUpdates` (substitua `<SEU_TOKEN>` pelo token do seu bot) em seu navegador.
   - Procure por `
"id": <SEU_CHAT_ID>`. Este é o seu `chat_id`.
   - Guarde este `chat_id`.

3. **Atualize `config.yaml`:**
   - Defina `notifications.telegram.enabled` para `true`.
   - Preencha `notifications.telegram.token` com o `token` do seu bot.
   - Preencha `notifications.telegram.chat_id` com o seu `chat_id`.

#### Configuração de Email

1. **Habilite o acesso a aplicativos menos seguros (ou use senha de aplicativo):**
   - Para Gmail, você precisará gerar uma **senha de aplicativo** (App Password) se tiver a verificação em duas etapas ativada. Vá para sua conta Google -> Segurança -> Senhas de app.
   - Se não tiver verificação em duas etapas, pode ser necessário habilitar 
o acesso a aplicativos menos seguros nas configurações de segurança da sua conta Google (não recomendado para segurança).

2. **Atualize `config.yaml`:**
   - Defina `notifications.email.enabled` para `true`.
   - Preencha `notifications.email.smtp_server` (ex: `smtp.gmail.com` para Gmail).
   - Preencha `notifications.email.smtp_port` (ex: `587` para TLS).
   - Preencha `notifications.email.sender_email` com o seu endereço de email.
   - Preencha `notifications.email.sender_password` com a senha de aplicativo gerada ou a senha da sua conta (se aplicável).
   - Preencha `notifications.email.receiver_email` com o endereço de email para onde os alertas serão enviados.

### 4. Implementar o Módulo de Coleta Real

O sistema vem com um `MockCollector` (`plugins/mock_collector.py`) que gera dados fictícios para testes. Para usar o sistema com dados reais do jogo, você precisará implementar seu próprio coletor. Siga estes passos:

1. **Crie um novo arquivo Python** em `plugins/` (ex: `my_game_collector.py`).
2. **Importe `BaseCollector`** e herde dela:
   ```python
   from .base_collector import BaseCollector
   
   class MyGameCollector(BaseCollector):
       async def authenticate(self) -> bool:
           # Implemente sua lógica de autenticação aqui
           pass

       async def get_game_data(self) -> dict:
           # Implemente sua lógica para coletar dados reais do jogo aqui
           # Retorne um dicionário no formato esperado pelo Analyzer
           pass
   ```
3. **Substitua o `MockCollector`** em `main.py` pelo seu novo coletor:
   - Altere `from plugins.mock_collector import MockCollector` para `from plugins.my_game_collector import MyGameCollector`.
   - Altere `self.collector = MockCollector()` para `self.collector = MyGameCollector()`.

Lembre-se que a coleta de dados de jogos online deve sempre respeitar os termos de serviço do jogo para evitar banimentos ou outras penalidades.

## Como Rodar o Sistema

### Localmente (Python)

```bash
python main.py
```

Para parar, pressione `Ctrl+C`.

### Com Docker

1. **Construir a imagem Docker:**
   ```bash
   docker build -t supremacy-monitor .
   ```

2. **Rodar o contêiner Docker:**
   ```bash
   docker run -d --name supremacy-monitor-app supremacy-monitor
   ```
   - O `-d` roda o contêiner em segundo plano.
   - Para ver os logs: `docker logs -f supremacy-monitor-app`
   - Para parar o contêiner: `docker stop supremacy-monitor-app`
   - Para remover o contêiner: `docker rm supremacy-monitor-app`

## Licença

Este projeto está licenciado sob a licença MIT. Veja o arquivo `LICENSE` para mais detalhes. (O arquivo LICENSE não foi criado, mas é uma boa prática incluir um.)
