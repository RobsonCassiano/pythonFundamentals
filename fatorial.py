# Autor: Robson Cassiano
# Projeto: Fatorial com loop while

import streamlit as st

st.title("Calculadora de Fatorial")
num = st.number_input("Digite um número inteiro não negativo:" )
fatorial = 1
while num > 0:
        # fatorial de 6! = 6*5*4*3*2*1
        fatorial = fatorial * num
        num = num - 1
        #print(f'A variavel num vale {num} e o fatorial vale {fatorial}')
if st.button('Calcular Fatorial'):
    st.success(f'O valor da fatorial de {int(num)}! é: {fatorial}')

    