for value in range(1,21):
    print(value)

for value in range(1,1000001):
    print(value)    

digits = list(range(1,1000001))
print(min(digits))
print(max(digits))
print(sum(digits))

even_numbers = list(range(1,21,2))
print(even_numbers)

multiples_of_3 = list(range(3,31,3))
print(multiples_of_3)

cubes = []
for value in range(1,11):
    cubes.append(value**3)

print(cubes)

cubes = [value**3 for value in range(1,11)]
print(cubes)