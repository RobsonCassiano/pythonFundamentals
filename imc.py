# Autor: Robson Cassiano
# Projeto IMC

#streamlit
import streamlit as st

# Titulo
st.title('Calculadora de IMC')
# Entrada de dados
peso = st.number_input('Didite seu peso')
altura = st.number_input('Digite sua altura')

# Botão
if st.button('Calcular IMC'):
    imc = peso / (altura ** 2)
    st.success(f'Seu IMC é: {imc:.2f}')

    # Estrutura condicional
    if imc < 18.5:
        st.warning("Você está abaixo do peso.")
    elif imc <= 24.9:
        st.success("Você está com o peso normal.")
    elif imc <= 29.9:
        st.warning("Você está com sobrepeso.")
    elif imc <= 34.9:
        st.warning("Você está com obesidade grau I.")
    elif imc <= 39.9:
        st.warning("Você está com obesidade grau II.")
    else:
        st.error("Você está com obesidade grau III.")

