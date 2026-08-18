maior_altura = 0
menor_altura = 1000
masculino = 0
feminino = 0
soma_masculino = 0
media_masculino = 0

for i in range(15):
    altura = float(input("Digite altura: "))
    genero = input("Digite gênero (F ou M):")

    if altura > maior_altura:
        maior_altura = altura

    if altura < menor_altura:
        menor_altura = altura

    if genero == "F":
        feminino += 1

    if genero == "M":
        masculino += 1
        soma_masculino += altura

if masculino > 0:
    media_masculino = soma_masculino / masculino


print(f"A maior altura é {maior_altura}cm")
print(f"A menor altura é {menor_altura}cm")
print(f"O número de pessoas do gênero femino é: {feminino}")
print(f"A média da altura das pessoas do gênero masculino é: {media_masculino}cm ")
