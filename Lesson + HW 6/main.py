numbers = [12, 7, 9, 24, 18, 5, 33, 42]
odd = []
count = 0

for number in numbers: 
    if number % 2 == 0:
        print(number) # Print even numbers
    else:
        odd.append(number)

    if number > 20:
        count += 1
   
print(count) # Print count of numbers greater than 20
print(odd) # Print odd numbers


        


