# Polynomial Addition using Arrays

p = list(map(int, input("Enter first polynomial coefficients: ").split()))
q = list(map(int, input("Enter second polynomial coefficients: ").split()))

n = max(len(p), len(q))

p += [0] * (n - len(p))
q += [0] * (n - len(q))

result = []

for i in range(n):
    result.append(p[i] + q[i])

print("Resultant Polynomial:")

terms = []

for i in range(n - 1, -1, -1):
    if result[i] != 0:
        terms.append(f"{result[i]}x^{i}")

print(" + ".join(terms))