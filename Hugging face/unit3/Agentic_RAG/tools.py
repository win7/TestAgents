from langchain_community.retrievers import BM25Retriever
from langchain_core.tools import Tool

from langchain_community.tools import DuckDuckGoSearchRun

search_tool = DuckDuckGoSearchRun(
    name="web_search",
    description="Useful for searching the web for current events, news, weather, or general knowledge."
)

from langchain_core.tools import Tool
import random

def get_weather_info(location: str) -> str:
    """Obtiene información meteorológica ficticia para una ubicación dada."""
    # Datos meteorológicos ficticios
    weather_conditions = [
        {"condition": "Lluvioso", "temp_c": 15},
        {"condition": "Despejado", "temp_c": 25},
        {"condition": "Ventoso", "temp_c": 20}
    ]
    # Seleccionar aleatoriamente una condición meteorológica
    data = random.choice(weather_conditions)
    return f"Clima en {location}: {data['condition']}, {data['temp_c']}°C"

# Inicializar la herramienta
weather_info_tool = Tool(
    name="get_weather_info",
    func=get_weather_info,
    description="Obtiene información meteorológica ficticia para una ubicación dada."
)

from langchain_core.tools import Tool
from huggingface_hub import list_models
from huggingface_hub import HfApi

def get_hub_stats(author: str) -> str:
    """Obtiene el modelo más descargado de un autor específico en Hugging Face Hub."""
    try:
        # Listar modelos del autor especificado, ordenados por descargas
        # models = list(list_models(author=author, sort="downloads", direction=-1, limit=1))
        api = HfApi()
        models = api.list_models(
            author=author,
            sort="downloads",
            limit=1,
        )

        if models:
            model = next(iter(models), None)
            return f"El modelo más descargado de {author} es {model.id} con {model.downloads:,} descargas."
        else:
            return f"No se encontraron modelos para el autor {author}."
    except Exception as e:
        return f"Error al obtener modelos para {author}: {str(e)}"

# Inicializar la herramienta
hub_stats_tool = Tool(
    name="get_hub_stats",
    func=get_hub_stats,
    description="Obtiene el modelo más descargado de un autor específico en Hugging Face Hub."
)

# Ejemplo de uso
# print(hub_stats_tool.invoke("facebook")) # Ejemplo: Obtener el modelo más descargado de Facebook

""" def get_sum(a: int, b: int) -> str:
    " ""Obtiene la suma de dos números." ""
    sum_ = a + b
    return f"La suma de {a} y {b} es: {sum_}"

# Inicializar la herramienta
calculator_tool = Tool(
    name="get_sum",
    func=get_sum,
    description="Obtiene la suma de dos números."
) """

from langchain_core.tools import tool

@tool
def calculator_tool(a: float, b: float) -> str:
    """Obtiene la suma de dos números."""
    sum_ = a + b
    return f"La suma de {a} y {b} es: {sum_}"