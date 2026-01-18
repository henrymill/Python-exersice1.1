import random
print("3-digit code (0-9):")
d1 = random.randint(0, 9)
d2 = random.randint(0, 9)
d3 = random.randint(0, 9)
print(f"{d1}{d2}{d3}")

print("\n4-digit code (1-6):")
n1 = random.randint(1, 6)
n2 = random.randint(1, 6)
n3 = random.randint(1, 6)
n4 = random.randint(1, 6)
print(f"{n1}{n2}{n3}{n4}")