"""
for(etapa1; etapa2; etapa3){
    //bloco de código
}
"""
# range() nao conta o ultimo numero, ele ignora, se eu quiser contar até 10, eu coloco 11 e assim por diante

for contador in range(1,11):
    print(contador)

print("-" * 60) 

# exemplo 2
# o -1 indica que a contagem é regressiva e vai diminuindo de 1 em 1, isto é o passo a passo do valor inicial ate o valor final.
for contador in range(10, 0, -1): # contagem regressiva
    print(contador, end=" ") # o end=" " faz com que a impressao fique na mesma linha, separada por espaço.)

print ("\n")
print("-" * 60) 

#exemplo 3 
for contador in range(0, 21, 2): # contagem de 2 em 2
    print(contador, end=".")
