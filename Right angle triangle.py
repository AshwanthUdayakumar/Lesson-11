print("Half Pyramid Pattern Of Stars (*):")
n=int(input("Enter a number please: "))
for i in range(n):
    for j in range(i+1):
        print("* ", end="")
    print()