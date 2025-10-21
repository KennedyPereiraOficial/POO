numeros = [20, 30, 40, 50, 60]
print("Lista original:", numeros)

print("Primeiro elemento:", numeros[0])
print("Elemento do meio:", numeros[len(numeros)//2])
print("Último elemento:", numeros[-1])

numeros[2] = 35
print("Lista após modificação:", numeros)

novo_numero = int(input("Digite um número para adicionar à lista: "))
numeros.append(novo_numero)
print("Lista após adicionar novo número:", numeros)

numeros.remove(numeros[1])
print("Lista após remoção:", numeros)
                            

