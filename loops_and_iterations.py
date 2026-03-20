#Print numbers from 1 to 20 using for loop
for i in range(1, 21):
    print(i)

# Print even numbers using while loop
num = 2
while num <= 20:
    print(num)
    num = num + 2

#Multiplication table using nested loop
for i in range(1, 6):
    for j in range(1, 6):
        print(i * j, end=" ")
    print()