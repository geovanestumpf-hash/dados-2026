frutas = ["morango", "tangerina", "abacaxi", "uva"]

# EXEMPLO DE ADICIONAR ELEMENTOS: NÃO USUAL
frutas = frutas + ["carambola"]
print(frutas)

# MÉTODO CORRETO DE ACRESCENTAR NO FINAL DA LISTA
frutas.append("laranja")
print(frutas)

# MÉTODO PARA ACRESCENTAR EM QUALQUER POSIÇÃO DA LISTA
frutas.insert(0,"banana")
print(frutas)

# MÉTODO PARA REMOVER ITEM DA LISTA
frutas.remove("uva")
print(frutas)

# MÉTODO PARA REMOVER A ÚLTIMA OCORRÊNCIA
frutas.pop()
print(frutas)

# MÉTODO PARA REMOVER EM QUAlQUER SITUAÇÃO
del frutas[0]
print(frutas)