# Autor: Robson Cassiano
# Projeto: Dicionario

escola = {
    #chave: valor
    "salas": "sala_12",
    "localizacao": "P19",
    "qtd_lugares": "17",
    "caracteristica":"ti"
}
#acessando dados de um dicionario
print(f'Sala disponivel: {escola["salas"]}')

#adicionando item no dicionario
escola["iluminacao"] = "led"
print(f'Iluminacao da sala {escola["iluminacao"]}')
