import math
pomoc = input()
n = math.ceil(len(pomoc)/2)
A = [n]
A = pomoc.split()
C = sorted(A)

def b_search(A):
    for i in range(1, len(A)+1):
        if str(i) not in A:
            return i

print(b_search(C))