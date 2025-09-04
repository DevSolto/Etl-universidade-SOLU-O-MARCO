"""Carga de dados de universidades em banco SQLite.

Este módulo fornece a classe `LoadData` para criar a tabela e inserir
registros de universidades em um arquivo SQLite.
"""

import sqlite3
from typing import Iterable
from .types import University


class LoadData:
    """Serviço de carga (load) de dados de universidades em SQLite.

    - db_path: caminho do arquivo SQLite onde os dados serão persistidos.
    """
    db_path: str

    def __init__(self, db_path: str = "universidades.db") -> None:
        """Cria uma instância configurada para um arquivo de banco.

        - db_path: caminho do arquivo `.db` (default: `universidades.db`).
        """
        self.db_path = db_path

    def loadData(self, universities: Iterable[University]) -> None:
        """Insere registros de universidades na tabela `universities`.

        - universities: iterável de dicionários no formato `University`.

        Cria a tabela se ela ainda não existir. Concatena listas de
        `web_pages` e `domains` em strings separadas por vírgula para armazenar
        em colunas `TEXT`.
        """
        con: sqlite3.Connection = sqlite3.connect(self.db_path)
        c: sqlite3.Cursor = con.cursor()

        c.execute(
            '''
            CREATE TABLE IF NOT EXISTS universities (
                id INTEGER PRIMARY KEY,
                name TEXT,
                country TEXT,
                state_province TEXT,
                web_pages TEXT,
                domains TEXT
            );
            '''
        )

        for university in universities:
            c.execute(
                '''
                INSERT INTO universities (name, country, state_province, web_pages, domains)
                VALUES (?,?,?,?,?);
                ''',
                (
                    university.get('name'),
                    university.get('country'),
                    university.get('state-province'),
                    ', '.join(university.get('web_pages', [])),
                    ', '.join(university.get('domains', [])),
                ),
            )

        con.commit()
        con.close()
