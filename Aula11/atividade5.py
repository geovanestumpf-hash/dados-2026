joao = {'Maria', 'Pedro', 'Lucas', 'Julia'}
marina = {'Pedro', 'Julia', 'Amanda', 'Carlos'}

# Quem são as pessoas em comum que eles seguem
#print(joao.intersection(marina))

#quem apenas marina segue e joao nao?
#print(marina - joao)

#quantas pessoas diferentes são seguidas pelos dois?
print(marina.union(joao))
print(len(joao | marina))