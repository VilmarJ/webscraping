import sqlite3
import json

def conectar_banco():
    bd = sqlite3.connect('produtos_maeto.db')
    return bd, bd.cursor()

def cria_tabela():
    bd, bd_cur = conectar_banco()

    bd_cur.execute("""CREATE TABLE IF NOT EXISTS PRODUTOS(
                   SKU INTEGER PRIMARY KEY,
                   TITULO TEXT,
                   PRECO FLOAT,
                   PRECO_PIX FLOAT,
                   VALOR_PARCELA FLOAT,
                   NUMERO_PARCELAS TEXT,
                   INFORMACOES_TECNICAS TEXT
                   )""")
    bd.commit()
    bd.close()


def registrar_produto(dados):
    bd, bd_cur = conectar_banco()

    bd_cur.execute("""
                    INSERT OR REPLACE INTO PRODUTOS
                   (SKU, TITULO, PRECO, PRECO_PIX, VALOR_PARCELA, NUMERO_PARCELAS, INFORMACOES_TECNICAS)
                   VALUES (?, ?, ?, ?, ?, ?, ?)""", (dados['SKU'], dados['Titulo'], dados['Preco'], dados['Preco_Pix'],
                   dados['Valor_Parcela'], dados['Numero_De_Parcelas'], json.dumps(dados['Informacoes_Tecnicas'], ensure_ascii=False)))
    
    bd.commit()
    bd.close()
