# Calculadora de IMC (Índice de Massa Corporal)
# Autor Robson
senha = input("Digite a senha para acessar a calculadora de IMC: ")
if senha == "batata":
    print("Acesso permitido.")
else:
    print("Acesso negado. Senha incorreta.")
nome = input("Digite seu nome: ")
peso = float(input("Digite seu peso em kg: "))
altura = float(input("Digite sua altura em metros: "))
imc = peso / (altura * altura)
print("Seu IMC é: ",imc)
print(f'Senhor(a) {nome} Seu IMC é: {imc:.2f}')
if imc < 18.5:
    print("Você está abaixo do peso.")
elif imc <= 24.9:
    print("Você está com o peso normal.")
elif imc <= 29.9:
    print("Você está com sobrepeso.")
elif imc <= 34.9:   
    print("Você está com obesidade grau I.")
elif imc <= 39.9:
    print("Você está com obesidade grau II.")
else:
    print("Você está com obesidade grau III.")

