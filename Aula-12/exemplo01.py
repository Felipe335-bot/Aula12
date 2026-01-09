import pandas as pd

produtos = ['Notebook','SmarthPhone','Tablet','Smarthwatch','Camera','Notebook']
qtds_estoque = [16, 28, 19, 13, 26, 9]

serie_produtos =  pd.Series(produtos)
serie_quantidade = pd.Series(qtds_estoque)

#print(serie_produtos)
#print(serie_produtos[1])
#print(serie_produtos[[2, 3]])
#print(serie_produtos[[2, 3]].values)

#-------------- Filtrando os elementos ------------------

#print(serie_quantidade[serie_quantidade < 20])
#print (serie_produtos[serie_produtos == 'Notebook'])
#print(serie_produtos[serie_produtos.str.startswith('Smart')])       #Filtra pelo inicio
#print(serie_produtos[serie_produtos.str.endswith('Phone')])         #Filtra pelo Final
#print(serie_produtos[serie_produtos.str.contains('Phone')])          #Filtra se contiver a palavra

#Operações 

#serie_quantidade = serie_quantidade + 10
#print(serie_quantidade)
# serie_quantidade[serie_quantidade > 10] += 25
# print(serie_quantidade)

# Multipicação
preco = [3000, 800, 2500, 600, 1990, 850]
total = serie_quantidade * preco
print(total)