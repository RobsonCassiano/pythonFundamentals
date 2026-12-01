# Calculadora de IMC (Índice de Massa Corporal)
# Autor Robson
import streamlit as st
st.title("Calculadora de IMC")
senha = st.text_input("Digite a senha para acessar a calculadora de IMC: ", type="password")
if senha == "batata":
    st.write("Acesso permitido.")
else:
    st.write("Acesso negado. Senha incorreta.")
nome = st.text_input("Digite seu nome: ")
peso = st.number_input("Digite seu peso em kg: ", min_value=0.0, step=0.1)
altura = st.number_input("Digite sua altura em metros: ", min_value=0.0, step=0.01)
imc = peso / (altura * altura)
st.write(f"Seu IMC é: {imc:.2f}")
if imc < 18.5:
    st.write("Você está abaixo do peso.")
elif imc <= 24.9:
    st.write("Você está com o peso normal.")
elif imc <= 29.9:
    st.write("Você está com sobrepeso.")
elif imc <= 34.9:   
    st.write("Você está com obesidade grau I.")
elif imc <= 39.9:
    st.write("Você está com obesidade grau II.")
else:
    st.write("Você está com obesidade grau III.")

