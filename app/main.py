"""Ponto de entrada principal do aplicativo."""

from services.agents import create_crew


def main():
    input_text = (
        "Startup HealthTech: Uma empresa fundada em 2025 especializada em aplicativos "
        "móveis para monitoramento de glicose em pacientes com diabetes. "
        "Oferece integração com dispositivos IoT e relatórios personalizados "
        "para médicos. Recebeu investimento de R$ 5 milhões em 2023 e atende "
        "mais de 10.000 usuários ativos."
    )
    crew = create_crew(input_text)
    result = crew.kickoff(inputs={"input_text": input_text})
    print(result)


if __name__ == "__main__":
    main()
