# Autor: Robson Cassiano
# Projeto: Loop for - Tabuada

#streamlit
import streamlit as st
num = st.number_input("Informe a tabuada que deseja calcular: ")
for i in range(1, 11):

    print(f"{num} x {i} = {num * i}")
   
