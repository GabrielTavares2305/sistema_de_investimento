import yfinance as yf 

ticker = "PETR4.SA"

acao = yf.Ticker(ticker)
dados = acao.history(period="5d")

preco_atual = dados["Close"].iloc[-1]
maxima = dados["High"].iloc[-1]
minima = dados["Low"].iloc[-1]
volume = dados["Volume"].iloc[-1]

print(f"Ação: {ticker}")
print(f"Preço atual: {preco_atual:.2f}")
print(f"Maxima do dia: {maxima:.2f}")
print(f"Minima do dia: {minima:.2f}")
print(f"Volume negociado: {volume:.2f}")
