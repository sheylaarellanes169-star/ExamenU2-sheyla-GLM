def mcm(semilla, a, m, n):
    nums = []
    x = semilla
    for _ in range(n):
        x = (a * x) % m
        nums.append(x / m)
    return nums

semilla = 7
a = 5
m = 11
n = 10
aleatorios = mcm(semilla, a, m, n)
print(aleatorios)