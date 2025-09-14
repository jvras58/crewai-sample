# Sample-CrewAI

Este projeto é exemplo que utiliza CrewAI para processar dados de entrada com agentes de IA, integrando um LLM da Groq (Llama 3.1).

## Pré-requisitos

- Python 3.12 ou superior
- Docker (opcional, para execução em container)
- Chave da API Groq (configure no arquivo `.env`)[https://console.groq.com/]
- Uv Astral (Um pacote Python extremamente rápido e gerenciador de projetos)[https://docs.astral.sh/uv/]

## Instalação

1. Instale as dependências e crie o ambiente virtual:
   ```bash
   uv sync
   ```

2. Configure o arquivo `.env` com sua chave da API Groq:
   ```
   GROQ_API_KEY=sua_chave_aqui
   ```

## Verificação de Código

Para verificar o código com Ruff:
```bash
uv run ruff check .
```

## Execução Local

Para executar o aplicativo localmente:
```bash
uv run python app/main.py
```

ou:
```bash
uv run agent
```


## Execução com Docker

1. Construa a imagem Docker:
   ```bash
   docker build -t sample_test:latest .
   ```

2. Execute com Docker Compose:
   ```bash
   docker-compose up -d
   ```

O aplicativo estará disponível na porta 8000.

## Estrutura do Projeto

- `app/main.py`: Ponto de entrada principal.
- `config/settings.py`: Configurações, incluindo o LLM.
- `services/agents.py`: Definição de agentes e tarefas com CrewAI.
- `utils/`: Utilitários (se aplicável).

## Dependências

- CrewAI
- LangChain
- python-dotenv
- Ruff (para desenvolvimento)