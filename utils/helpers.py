import sys
import os
import polars as pl
import pandas as pd
from sqlalchemy import create_engine
from datetime import date
from dateutil.relativedelta import relativedelta

# Sobe até a raiz do projeto e entra em src/
sys.path.append(os.path.abspath(os.path.join(os.getcwd(), '../../src')))
from config import *

hoje = date.today()

dt_Y_1 = hoje - relativedelta(years=1)
dt_Y_1_formatado = dt_Y_1.strftime('%Y-%m-%d')

# =========================
# CONEXÃO COM O BANCO
# =========================
def criar_conexao():
    conn_str = f"postgresql://{DB_PEDIDOS_CONFIG['user']}:{DB_PEDIDOS_CONFIG['password']}@{DB_PEDIDOS_CONFIG['host']}:{DB_PEDIDOS_CONFIG['port']}/{DB_PEDIDOS_CONFIG['database']}"
    return create_engine(conn_str)

engine = criar_conexao()

def consultar_informacoes(sql):
    try:
        return pl.read_database(sql, engine)
    
    except Exception as e:
        print("Erro inesperado:", e)