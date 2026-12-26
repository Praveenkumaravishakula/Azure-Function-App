import os
import struct

import pyodbc
from azure.identity import DefaultAzureCredential


SQL_SERVER = os.environ["SQL_SERVER"]
SQL_DATABASE = os.environ["SQL_DATABASE"]

SQL_COPT_SS_ACCESS_TOKEN = 1256


def get_sql_connection():
    credential = DefaultAzureCredential(
        exclude_interactive_browser_credential=True
    )

    access_token = credential.get_token(
        "https://database.windows.net/.default"
    ).token

    token_bytes = access_token.encode("utf-16-le")

    token_struct = struct.pack(
        f"<I{len(token_bytes)}s",
        len(token_bytes),
        token_bytes
    )

    connection_string = (
        "DRIVER={ODBC Driver 18 for SQL Server};"
        f"SERVER=tcp:{SQL_SERVER},1433;"
        f"DATABASE={SQL_DATABASE};"
        "Encrypt=yes;"
        "TrustServerCertificate=no;"
        "Connection Timeout=60;"
    )

    return pyodbc.connect(
        connection_string,
        attrs_before={
            SQL_COPT_SS_ACCESS_TOKEN: token_struct
        }
    )
