#Дан список A размера N. Вывести его элементы в следующем порядке: A1, A2, AN,
# AN-1 , A3 , A4 , AN-2, AN-3, ... .
import random
n = int(input("Введите N: "))
A = [random.randint(1, 100) for _ in range(n)]
print("Исходный:", A)
left = 0
right = n - 1
for i in range(n):
    if i % 2 == 0:
        print(A[left], end=" ")
        left += 1
    else:
        print(A[right], end=" ")
        right -= 1

