# Autor: Robson Cassiano
# Projeto: API_cotacao- teve def é uma funcao

#requisicao http - GET exibir informacoes
import requests

#funcao para consultar a cotacao do dolar
def consultar_dolar():
    # acesso a URL
    url = f"https://economia.awesomeapi.com.br/last/USD-BRL,EUR-BRL,BTC-BRL"
    responsa = requests.get(url, timeout=10)  # Adiciona um tempo limite de 10 segundos
    responsa.raise_for_status()  # Verifica se a requisição foi bem-sucedida
    dados = responsa.json()

 # variaveis das moedas

    valor_dolar = dados['USDBRL']['bid']
    valor_euro = dados['EURBRL']['bid']
    valor_bitcoin = dados['BTCBRL']['bid']

    return valor_dolar, valor_euro, valor_bitcoin

# funcao para converter reais em dolares, euros e bitcoins
def converter_moeda(reais, valor_dolar, valor_euro, valor_bitcoin):

    #conversão
    dolares = reais / float(valor_dolar)
    euros = reais / float(valor_euro)
    bitcoins = reais / float(valor_bitcoin)

    return dolares, euros, bitcoins

try:
    #Entrada de dados
    reais = float(input("Digite o valor em reais: "))

    if reais < 0:
        print("Valor inválido. Digite um valor positivo.")
    else:
        valor_dolar, valor_euro, valor_bitcoin = consultar_dolar()
        dolares, euros, bitcoins = converter_moeda(reais, valor_dolar, valor_euro, valor_bitcoin)

        print('\n------ Cotação atual das moedas ------')
        print(f'R$ {dolares:.2f}')
        print(f'R$ {euros:.2f}')
        print(f'R$ {bitcoins:.2f}')

        print(f'\n--------------CONERSAO DE MOEDAS------------------')
        print(f'Valor em reais R$ {reais:.2f} equivalem a:')
        print(f'R$ {dolares:.2f} dólares')
        print(f'R$ {euros:.2f} euros')
        print(f'R$ {bitcoins:.2f} bitcoins')

except ValueError:
            print("Erro: Por favor, digite um valor numérico válido.")
except requests.RequestException:
            print("Erro: Não foi possível consultar a cotação das moedas.")