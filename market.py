import yfinance as yf
from datetime import datetime

def buscar_preco(ticker):
    acao = yf.Ticker(ticker)
    dados = acao.history(period="1d")

    if dados.empty:
        return None
    
    preco = dados["Close"].iloc[-1]
    data_atual = datetime.now().strftime("%Y-%m-%d")

    return ticker,preco, data_atual