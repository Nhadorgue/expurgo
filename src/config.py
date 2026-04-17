import os
from dotenv import load_dotenv

load_dotenv()

DB_PEDIDOS_CONFIG = {
    "host": os.getenv("DB_HOST"),
    "port": os.getenv("DB_PORT"),
    "database": "pedidos_db",
    "user": os.getenv("DB_USER"),
    "password": os.getenv("DB_PASSWORD")
}
