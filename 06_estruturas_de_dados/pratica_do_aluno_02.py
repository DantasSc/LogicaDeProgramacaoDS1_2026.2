# TODO: Crie a matriz 2x2 e calcule a soma
soma=0
matriz = [
    [],
    []
]
for i in range(2):
    numero=int(input("Digite um número: "))
    matriz[0].append(numero)
for i in range(2):
    numero=int(input("Digite um número: "))
    matriz[1].append(numero)
# Escreva a lógica de soma aqui
for linha in matriz:
    for elemento in linha:
        soma +=elemento

print(f"A soma dos números é:{soma} ")