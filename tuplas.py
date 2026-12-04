# Autor: Robson Cassiano
# Projeto: Tuplas
# * remove os parenteses, virgulas etc mas não muda a tupla
# sep formata a saida, default é espaço

meses = ('jan', 'fev', 'mar', 'abr', 'mai', 'jun', 'jul', 'ago', 'set', 'out', 'nov', 'dez')
print(meses)
print(*meses)
print(*meses, sep=' | ')



