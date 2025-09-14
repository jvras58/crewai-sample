"""Definição de agentes e tarefas usando CrewAI."""

from crewai import Agent, Crew, Task

from config.settings import get_llm

llm = get_llm()

# Definição do agente
data_processor = Agent(
    role="Processador de Dados",
    goal="Ler e processar dados de entrada",
    backstory="Você é um especialista em manipulação de dados com Python.",
    llm=llm,
    verbose=True,
)

# Tarefa exemplo
process_task = Task(
    description="Processar o texto fornecido: {input_text}",
    agent=data_processor,
    expected_output="Dados processados em formato JSON.",
)


# Crew (equipe de agentes)
def create_crew(input_text: str):
    return Crew(
        agents=[data_processor],
        tasks=[process_task],
        verbose=True,  # Nível de logging
    )
