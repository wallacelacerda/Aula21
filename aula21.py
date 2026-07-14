import numpy as np

# Criando um array a partir de variáveis quantitativas
dados_vendas = np.array([12, 15, 17, 20, 22, 25, 28, 30, 35, 150])
dados_vendas = np.array([3, 7, 8, 10, 14, 18, 21, 25])
dados_vendas = np.array([5, 6, 7, 8, 9, 10, 11, 12, 13, 14])
dados_vendas = np.array([2, 4, 6, 8, 10, 12, 15, 18, 22, 30])
media_vendas = np.mean(dados_vendas)

#Calculando a Mediana (robusta a extremos)
mediana_vendas = np.median(dados_vendas)
Distância = (media_vendas - mediana_vendas) / mediana_vendas

print(dados_vendas)
print(media_vendas)
print(mediana_vendas)
print(Distância)