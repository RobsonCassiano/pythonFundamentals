# Autor: Robson Cassiano
# Projeto: API cotacao 

#requisicao http - GET exibir informacoes
import requests


# acesso a URL
url = f"https://economia.awesomeapi.com.br/last/USD-BRL,EUR-BRL,BTC-BRL"
responsa = requests.get(url)
dados = responsa.json()
# variaveis das moedas

valor_dolar = dados['USDBRL']['bid']
valor_euro = dados['EURBRL']['bid']
valor_bitcoin = dados['BTCBRL']['bid']

print(dados)


print(f"Cotação do Dolar: {valor_dolar}")
print(f"Cotação do Euro: {valor_euro}")
print(f"Cotação do Bitcoin: {valor_bitcoin}")

