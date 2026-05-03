import random

def generate_random(size):
    return [random.randint(1, 100000) for _ in range(size)]

def generate_sorted(size):
    return list(range(size))

def generate_reverse(size):
    return list(range(size, 0, -1))
