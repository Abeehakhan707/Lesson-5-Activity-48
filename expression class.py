class Expression:
    def __init__(self, a, b, c):
        self.a = a
        self.b = b
        self.c = c

    def solve(self):
        result = (self.a + self.b) * self.c
        return result

exp = Expression(5, 3, 2)

print("Result of the expression (a + b) * c is:", exp.solve())
