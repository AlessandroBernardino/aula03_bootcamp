from collections import Counter
#preciso avaliar as variaveis quantidade e preco
""" 
quantidade = 40
preco = 20

if quantidade > 0 and preco > 0:
  print("valores validos")
else:
  print("valores invalidos") """
  
""" for i in range(1,5):
  print(i) """
  #utilizamos o método Counter do módulo, ele separa a palavra e conta a quantidade de se repete
paragrafo = "hoje é nossa segunda aula do bootcamp, bootcamp de python"
paragrafo = paragrafo.lower().replace(",","").split()
print(Counter(paragrafo))