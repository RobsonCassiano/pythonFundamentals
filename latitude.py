# Autor: Robson Cassiano
# Projeto: Uso de dicionario no consumo de API
# latitude, longitude, altitude, velocidade, direcao, data e hora

import requests
import streamlit as st


st.title("Latitude, Longitude, Altitude, Velocidade, Direção, Data e Hora")
st.write("Informe um CEP com 8 números para consulta.")

with st.form("busca_cep"):
    cep = st.text_input("CEP", placeholder="Ex.: 01001000")
    buscar = st.form_submit_button("Buscar")

if buscar:
    cep = cep.strip()

    if not cep.isdigit() or len(cep) != 8:
        st.error("Digite um CEP válido com exatamente 8 números.")
    else:
        url = f"https://cep.awesomeapi.com.br/search/{cep}"

        try:
            resposta = requests.get(url, timeout=10)
            resposta.raise_for_status()
            dados = resposta.json()

            if dados.get("erro"):
                st.error("CEP não encontrado. Confira o número e tente novamente.")
            else:
                st.success("Endereço encontrado")
                st.write(f"**Logradouro:** {dados.get('logradouro') or 'Não informado'}")
                st.write(f"**Bairro:** {dados.get('bairro') or 'Não informado'}")
                st.write(f"**Cidade:** {dados.get('localidade') or 'Não informada'}")
                st.write(f"**UF:** {dados.get('uf') or 'Não informada'}")
                st.write(f"**CEP:** {dados.get('cep') or cep}")
        except requests.RequestException as erro:
            st.error(f"Não foi possível consultar o ViaCEP. Tente novamente. ({erro})")
        except ValueError:
            st.error("A resposta do serviço não pôde ser interpretada.")
