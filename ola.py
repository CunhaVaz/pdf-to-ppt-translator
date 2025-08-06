
print("Olá Francisco, o VS Code está a funcionar com Python!")

nome = input("Como te chamas? ")

try:
    idade = int(input("Quantos anos tens? "))
    print(f"Olá {nome}, tens {idade} anos.")

    if idade >= 18:
        print("És maior de idade.")
    else:
        print("És menor de idade.")

except ValueError:
    print("Por favor, escreve a idade usando apenas números.")