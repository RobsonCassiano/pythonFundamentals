# Autor: Robson Cassiano
# Projeto: Consumo de API com streamlit

# Importaçao das bibliotecas
import streamlit as st
import requests

# Configuração da página
st.title('💵 Cotação do Dólar')
st.write('Consulte a cotação atual e converta Reais em dolares.')

# Consulta a cotação do dolar
url = f"https://economia.awesomeapi.com.br/last/USD-BRL,EUR-BRL,BTC-BRL"
responsa = requests.get(url)
dados = responsa.json()
valor_dolar = float(dados['USDBRL']['bid'])

# exibe a cotação
st.metric('Cotação atual do dolar', f'R$ {valor_dolar:.2f}')

# entrada do valor em reais
reais = st.number_input('Digite o valor em Reais (R$): ',
                        min_value=0.0,
                        step=1.0)

# Conversão
if st.button('Converter'):
    dolares = reais / valor_dolar

    st.success(f' o valor R$ {reais:.2f} equivalem a U$ {dolares:.2f}')
    
