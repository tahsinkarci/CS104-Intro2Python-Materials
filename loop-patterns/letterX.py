n = int(input("Enter the value of X (height of the X-shape): "))

if n >= 3 and n % 2 == 1:
    for i in range(n):
        for j in range(n):
            if j == i or j == n-i-1:
                print('*', end="")
            else: 
                print(' ', end="")
        print()
else:
    print("X must be an odd number at least 3 to form a valid X-shape.")