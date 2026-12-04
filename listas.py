# Autor: Robson Cassiano
# Projeto: Listas
# sempre em colchetes, mutaveis, aceita ajuste , etc
# lista de desejos
#            0            1       2       3
desejos = ['dinheiro', 'carro', 'ps5', 'viagem']
print(desejos)

# adicionar item na lista

desejos.append('Macbook')
print(desejos)

#alterar item na lista
#mudar carro para BMW
desejos[1] = 'BMW'
print(desejos)

#deletar item da lista
#excluir BMW da lista
del desejos[1]
print(desejos)

#inserir na posicao 1 o item
desejos.insert(1, 'Dodge Ram')
print(desejos)

# ordenar a lista
desejos.sort()
print(desejos)