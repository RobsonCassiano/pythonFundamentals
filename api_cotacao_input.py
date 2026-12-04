# Autor: Robson Cassiano
# Projeto: API_cotacao-INPUT cotacao 

#requisicao http - GET exibir informacoes
import requests

#Entrada de dados
reais = float(input("Digite o valor em reais: "))



# acesso a URL
url = f"https://economia.awesomeapi.com.br/last/USD-BRL,EUR-BRL,BTC-BRL"
responsa = requests.get(url)
dados = responsa.json()
# variaveis das moedas

valor_dolar = dados['USDBRL']['bid']
valor_euro = dados['EURBRL']['bid']
valor_bitcoin = dados['BTCBRL']['bid']

print(f'Cotação atual do dolar: {valor_dolar}')
print(f'Cotação atual do euro: {valor_euro}')
print(f'Cotação atual do bitcoin: {valor_bitcoin}')

#conversão
dolares = reais / float(valor_dolar)
euros = reais / float(valor_euro)
bitcoins = reais / float(valor_bitcoin)

print(f'R$ {dolares:.2f}')
print(f'R$ {euros:.2f}')
print(f'R$ {bitcoins:.2f}')

