class LCG:
    def __init__(self, seed):
        self.a = 1664525
        self.c = 1013904223
        self.m = 2**32
        self.state = seed

    def next_digit(self):
        self.state = (self.a * self.state + self.c) % self.m
        return self.state % 10 

rng = LCG(seed=123)

for _ in range(10):
    print(rng.next_digit())
