# Autor: Robson Cassiano
# Projeto: Fatorial com loop for

import streamlit as st

st.title("Calculadora de Fatorial")
num = st.number_input("Digite um número: ", )

if st.button("Calcular fatorial"):
    fatorial = 1
    for i in range(1, int(num) + 1):
        fatorial *= i

    st.success(f"{int(num)}! = {fatorial}")
