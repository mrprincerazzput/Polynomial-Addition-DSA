#plynomial engg equation

class Polynomial:
    def __init__(self):
        self.terms = []

    def input_polynomial(self):
        n = int(input("Enter number of terms: "))

        for i in range(n):
            coeff = int(input("Enter coefficient: "))
            power = int(input("Enter exponent: "))

            self.terms.append([power, coeff])

        # Sort terms by exponent
        self.terms.sort(reverse=True)

    def display(self):
        for power, coeff in self.terms:
            print(f"{coeff}x^{power}", end=" ")
        print()

    def add(self, p2):
        result = []
        i = j = 0

        # Merge two sorted polynomial arrays
        while i < len(self.terms) and j < len(p2.terms):

            if self.terms[i][0] == p2.terms[j][0]:
                coeff = self.terms[i][1] + p2.terms[j][1]

                if coeff != 0:
                    result.append([self.terms[i][0], coeff])

                i += 1
                j += 1

            elif self.terms[i][0] > p2.terms[j][0]:
                result.append(self.terms[i])
                i += 1

            else:
                result.append(p2.terms[j])
                j += 1

        result.extend(self.terms[i:])
        result.extend(p2.terms[j:])

        return result

# Main Program
p1 = Polynomial()
p2 = Polynomial()

print("Enter First Polynomial:")
p1.input_polynomial()

print("Enter Second Polynomial:")
p2.input_polynomial()

result = p1.add(p2)

print("\nResultant Polynomial:")
for power, coeff in result:
    print(f"{coeff}x^{power}", end=" + ")