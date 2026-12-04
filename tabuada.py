# Autor: Robson Cassiano
# Projeto: Loop while - Tabuada

#streamlit
import streamlit as st
tabuada = st.number_input("Informe a tabuada que deseja calcular: ")
i = 1
while i <= 10:
    st.success(f"{tabuada} x {i} = {tabuada * i}")
    i = i + 1


