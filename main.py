from database import criar_tabela, inserir_acao
from market import buscar_preco

def executar(ticker):
    criar_tabela()

    resultado = buscar_preco(ticker)

    if resultado:
        ticker, preco, data = resultado
        inserir_acao(ticker, preco, data)
        print(f"{ticker} salvo no banco com preço {preco:.2f}")
    else:
        print("Nao achei o ticker")


if __name__ == "__main__":
    executar("PETR4.SA")