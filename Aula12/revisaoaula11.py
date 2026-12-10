python = {'Ana', 'Bruno', 'Carlos', 'Daniel'}
ia = {'Carlos', 'Daniel', 'Eduardo', 'Fernanda'}
web = {'Ana', 'Carlos', 'Gabriel', 'Helena'}

# Quem participou de pelo menos um dos minicursos
print(python | ia | web) # UNION
print(python.union(ia).union(web)) #union tradicional

# Quem participou dos 3 minicursos
print(python & ia & web)
print(python.intersection(ia).intersection(web))

# Quem participou somente do curso web
print(web - python - ia)

# Quantas pessoas participaram dos cursos
print(len(web | python | ia))