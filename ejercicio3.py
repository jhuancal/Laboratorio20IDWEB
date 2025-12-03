N = int(input("Ingrese N (>=3): "))
while N < 3:
    N = int(input("N debe ser >=3, ingrese nuevamente: "))

matriz = [[0]*N for _ in range(N)]

num = 1
izq, der, arriba, abajo = 0, N-1, 0, N-1

while izq <= der and arriba <= abajo:
    for j in range(izq, der+1):
        matriz[arriba][j] = num
        num += 1
    arriba += 1

    for i in range(arriba, abajo+1):
        matriz[i][der] = num
        num += 1
    der -= 1

    for j in range(der, izq-1, -1):
        matriz[abajo][j] = num
        num += 1
    abajo -= 1

    for i in range(abajo, arriba-1, -1):
        matriz[i][izq] = num
        num += 1
    izq += 1

for fila in matriz:
    print(fila)
