def soma(a,b,c):
    return a+b+c
    #resultado = a+b+c
    #return resultado

print(f"Resultado: {soma(20,40,10)}") # Pode fazer assim ou com variável

def cadastro(nome:str, idade:int):
    print(nome, idade)

# POR PADRAO TEM QUE PASSAR NA ORDEM, MAS SE NOMEAR IGUAL ABAIXO NAO
# PRECISA

cadastro(idade=20, nome="Roberto")

#PARÂMETROS DEFAULT;

def saudar(nome="Visitante"):
    print(nome)

saudar()
saudar("Roni")