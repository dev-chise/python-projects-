numbers = [8, 2, 5, 2, 2]
count =0
for num in numbers:
    num+=count 
    print("x" * num)
# "for"for printing out coordinates 
for x in range(5):
    for y in range(5):
        print(f'({x}, {y})')