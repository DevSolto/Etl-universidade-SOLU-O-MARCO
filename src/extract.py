"""Extração de dados de universidades via API Hipolabs.

Este módulo fornece a classe `ExtractData` para buscar universidades
por país na API pública `universities.hipolabs.com`.
"""

from typing import List, cast

import requests
from .types import University

class ExtractData:
    """Serviço de extração de universidades da API Hipolabs.

    Responsável por realizar requisições HTTP e converter a resposta
    em uma lista tipada de registros `University`.
    """

    def __init__(self) -> None:
        """Inicializa o serviço de extração.

        Não recebe configurações no momento, mas o construtor existe
        para manter simetria com outras classes de serviço.
        """
        pass

    def extractData(self, country: str) -> List[University]:
        """Busca universidades por país.

        - country: nome do país em inglês (ex.: "Brazil", "United States").
        - returns: lista de `University` retornada pela API.
        - raises: `requests.HTTPError` se a resposta não for 2xx.
        """
        url: str = f"http://universities.hipolabs.com/search?country={country}"

        response = requests.get(url)
        response.raise_for_status()
        universities = cast(List[University], response.json())

        return universities
