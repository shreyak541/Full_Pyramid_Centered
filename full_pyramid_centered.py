print("                  Full Pyramid (Centered)                   ")
print("------------------------------------------------------------")

n = int(input("\nEnter number of rows: "))

for i in range(1, n+1):
    print(" " * (n - i) + "*" * (2*i - 1))
