number = int(input("Digite um número para ver a tabuada: "))

for i in range(1, 11):

    t = i * number
    print(f"{number} x {i} = {t}")