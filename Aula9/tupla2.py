times = ("Flamengo", "Vasco", "Botafogo", "Fluminense", "America", "Serrano")

print(sorted(times)) # Ordem Crescente
print(tuple(reversed(times))) # Inversa dos elementos
print(sorted(times, reverse=True)) # Ordem decrescente

times2 = (
    (1, "Flamengo"), 
    (2, "Vasco"), 
    (3, "Botafogo"), 
    (4,"Fluminense"), 
    (5, "America"), 
    (6, "Serrano"))

print(sorted(times2, key=lambda time:time[0], reverse=True))