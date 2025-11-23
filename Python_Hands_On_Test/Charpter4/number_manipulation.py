for value in range(1,21):
    if value % 2 == 1:
        print(value)
    else:
        continue
    
for value in range(1,31):
    if value % 3 == 0:
        print(value)
    else:
        continue
    
    
cubes = [value ** 3 for value in range(1,11)]
print(cubes)

    