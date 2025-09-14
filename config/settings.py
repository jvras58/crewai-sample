"""Configurações do projeto, incluindo a configuração do LLM com Groq."""

import os

from crewai import LLM
from dotenv import load_dotenv

load_dotenv()


def get_llm():
    """Retorna o LLM configurado com Groq usando Llama da Meta."""
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        raise ValueError("GROQ_API_KEY não encontrada no .env")

    return LLM(
        model="groq/llama-3.1-8b-instant",
        api_key=api_key,
        temperature=0.7,  # Controle de criatividade (0-1)
    )
